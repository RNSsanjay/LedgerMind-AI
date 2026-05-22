import json

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_http_methods

from .agents import AGENT_PROMPTS, AGENT_PROVIDER, run_agent
from .extraction import parse_extraction
from .models import AIInteraction
from .providers import AIConfigurationError, AIProviderError, route_prompt
from .workflows import WORKFLOWS, run_workflow


@login_required
def ai_hub(request):
    agents = []
    for agent_id in AGENT_PROMPTS:
        agents.append({
            "id": agent_id,
            "name": agent_id.replace("_", " ").title(),
            "provider": AGENT_PROVIDER.get(agent_id, "gemini"),
        })
    return render(
        request,
        "ai_services/hub.html",
        {
            "agents": agents,
            "workflows": [
                {"id": k, **{n: v[n] for n in ("name", "description", "provider")}}
                for k, v in WORKFLOWS.items()
            ],
        },
    )


def _save_interaction(user, provider, prompt, response, **extra):
    AIInteraction.objects.create(
        user=user if user.is_authenticated else None,
        provider=provider,
        prompt=prompt,
        response=response,
        **extra,
    )


def _api_error(exc, status=503):
    if isinstance(exc, AIConfigurationError):
        return JsonResponse({"error": str(exc)}, status=status)
    if isinstance(exc, AIProviderError):
        return JsonResponse({"error": str(exc)}, status=502)
    if isinstance(exc, ValueError):
        return JsonResponse({"error": str(exc)}, status=400)
    return JsonResponse({"error": "Unexpected server error"}, status=500)


@login_required
@require_http_methods(["POST"])
def chat_api(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    prompt = (data.get("prompt") or "").strip()
    if not prompt:
        return JsonResponse({"error": "Prompt is required"}, status=400)

    module = data.get("module", "general")
    prefer = data.get("provider", "auto")

    try:
        result = route_prompt(prompt, module=module, prefer=prefer)
        extractions = parse_extraction(result["text"])
        result["extractions"] = extractions
    except (AIConfigurationError, AIProviderError) as e:
        return _api_error(e)

    _save_interaction(
        request.user,
        result["provider"],
        prompt,
        result["text"],
        module=module,
    )
    return JsonResponse(result)


@login_required
@require_http_methods(["POST"])
def agent_api(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    agent_id = data.get("agent_id", "")
    message = (data.get("message") or "").strip()
    extra_context = (data.get("context") or "").strip()

    if not agent_id or not message:
        return JsonResponse({"error": "agent_id and message are required"}, status=400)

    try:
        result = run_agent(agent_id, message, context=extra_context)
    except (AIConfigurationError, AIProviderError, ValueError) as e:
        return _api_error(e)

    _save_interaction(
        request.user,
        result["provider"],
        message,
        result["response"],
        module=agent_id,
        agent_id=agent_id,
    )
    return JsonResponse(result)


@login_required
@require_http_methods(["POST"])
def workflow_api(request):
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    workflow_id = data.get("workflow_id", "")
    business_data = (data.get("business_data") or "").strip()

    if not workflow_id:
        return JsonResponse({"error": "workflow_id is required"}, status=400)

    try:
        result = run_workflow(
            workflow_id,
            business_data or "Use live ERP data from the system.",
            use_live_data=True,
        )
        extractions = parse_extraction(result["result"])
        result["extractions"] = extractions
    except (AIConfigurationError, AIProviderError, ValueError) as e:
        return _api_error(e)

    _save_interaction(
        request.user,
        result["provider"],
        business_data,
        result["result"],
        module="workflow",
        workflow_id=workflow_id,
    )
    return JsonResponse(result)
