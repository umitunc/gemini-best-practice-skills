# Budgeted Multi-Agent Architecture & Quality Audit Workflow
# Run inside Antigravity via:
#   run_workflow(ScriptPath="<repo>/workflows/parallel_repo_audit.py", Description="Budgeted parallel codebase audit")

phase("1. Map Modules")
modules = await agent(
    "List the top-level functional directories or packages in this workspace worth auditing (max 8). Return relative paths only.",
    schema={"type": "array", "items": {"type": "string"}},
    role="Architecture Mapper",
    model="flash",
)
log(f"Discovered {len(modules)} target modules:", modules)

phase("2. Parallel Specialist Audit")


async def run_parallel_audit(scope):
    findings = await parallel(
        modules,
        lambda mod: agent(
            f"Audit '{mod}' against the workspace constitution (modularity <350 lines, clean layer boundaries, "
            "memory/resource disposal, security & error handling). Return at most 4 concise prioritized bullets or 'PASS'.",
            schema={"type": "string"},
            role=f"Audit {mod}",
            model="flash",
        ),
    )
    usage = tokens_used(scope)
    log(f"Parallel audit token usage (incl. cache reads): {usage['total_tokens']}")
    return findings


try:
    reports = await with_budget(run_parallel_audit, max_tokens=500_000, max_agents=10, max_seconds=300)
except BudgetExceeded as exc:
    log("Stopped cleanly by workflow budget guard:", exc)
    reports = []

phase("3. Executive Synthesis")
if reports:
    summary = await agent(
        "Synthesize these module audit findings into a ranked action plan ([blocking], [important], [nit]):\n\n"
        + "\n---\n".join(f"Module {m}:\n{r}" for m, r in zip(modules, reports)),
        schema={"type": "string"},
        role="Lead Architect Synthesizer",
        model="inherit",
    )
    print(summary)
