# Connascence Scan Summary

- Project: `mirofish`
- Path: `D:\Projects\mirofish`
- Git branch: `main`
- Git commit: `a42f0ff052e8153402504d6a6c9254d7f967d717`
- Dirty before scan: `False`
- Scan succeeded: `True`
- Python files staged: `46`

## Commands Run
- `C:\Python312\python.exe -m analyzer C:\Users\17175\Desktop\_SCRATCH\connascence-portfolio-scan-2026-06-06\raw-results\mirofish\mirror --format json --output C:\Users\17175\Desktop\_SCRATCH\connascence-portfolio-scan-2026-06-06\raw-results\mirofish\connascence.raw.json --no-duplication --compliance-threshold 0 --max-god-objects 999999` (exit 0)
- `connascence_portfolio_runner.py generate-sarif-from-json D:\Projects\mirofish\docs\connascence\scan-2026-06-06\connascence.json` (exit 0)
- `C:\Python312\python.exe -m analyzer.ast_engine --path C:\Users\17175\Desktop\_SCRATCH\connascence-portfolio-scan-2026-06-06\raw-results\mirofish\mirror --analyzer god_object --output C:\Users\17175\Desktop\_SCRATCH\connascence-portfolio-scan-2026-06-06\raw-results\mirofish\god-object.raw.json` (exit 0)

## Counts By Severity

- low: 4224
- medium: 594
- high: 25
- critical: 15

## Counts By Type

- connascence_of_meaning: 3847
- CoV: 495
- connascence_of_type: 183
- CoP: 94
- connascence_of_convention: 89
- connascence_of_execution: 68
- connascence_of_timing: 32
- connascence_of_algorithm: 29
- god_object: 15
- CoA: 6

## Top Files

- `D:\Projects\mirofish\backend\app\services\report_agent.py`: 558
- `D:\Projects\mirofish\backend\app\services\zep_tools.py`: 454
- `D:\Projects\mirofish\backend\app\services\oasis_profile_generator.py`: 428
- `D:\Projects\mirofish\backend\scripts\run_parallel_simulation.py`: 426
- `D:\Projects\mirofish\backend\app\services\simulation_runner.py`: 398
- `D:\Projects\mirofish\backend\app\api\report.py`: 177
- `D:\Projects\mirofish\backend\app\api\simulation_prepare_routes.py`: 176
- `D:\Projects\mirofish\backend\scripts\run_reddit_simulation.py`: 166
- `D:\Projects\mirofish\backend\scripts\run_twitter_simulation.py`: 163
- `D:\Projects\mirofish\backend\app\api\graph.py`: 155

## Top 10 Actionable Findings

1. `D:\Projects\mirofish\backend\scripts\run_twitter_simulation.py:385` - Class 'TwitterSimulationRunner' is a God Object (business_logic context): Low cohesion (0.10) in business logic class
2. `D:\Projects\mirofish\backend\scripts\run_reddit_simulation.py:385` - Class 'RedditSimulationRunner' is a God Object (business_logic context): Low cohesion (0.10) in business logic class
3. `D:\Projects\mirofish\backend\app\services\zep_tools.py:400` - Class 'ZepToolsService' is a God Object (config context): Lines of code (1023) exceeds config threshold (800); Very low cohesion (0.10)
4. `D:\Projects\mirofish\backend\app\services\zep_entity_reader.py:71` - Class 'ZepEntityReader' is a God Object (config context): Very low cohesion (0.10)
5. `D:\Projects\mirofish\backend\app\services\simulation_runner.py:198` - Class 'SimulationRunner' is a God Object (config context): Method count (31) exceeds config threshold (30); Lines of code (1260) exceeds config threshold (800); Very low cohesion (0.10)
6. `D:\Projects\mirofish\backend\app\services\simulation_manager.py:123` - Class 'SimulationManager' is a God Object (config context): Very low cohesion (0.10)
7. `D:\Projects\mirofish\backend\app\services\simulation_ipc.py:121` - Class 'SimulationIPCClient' is a God Object (business_logic context): Low cohesion (0.17) in business logic class
8. `D:\Projects\mirofish\backend\app\services\simulation_ipc.py:324` - Class 'SimulationIPCServer' is a God Object (business_logic context): Low cohesion (0.56) in business logic class
9. `D:\Projects\mirofish\backend\app\services\simulation_config_generator.py:199` - Class 'SimulationConfigGenerator' is a God Object (config context): Very low cohesion (0.10)
10. `D:\Projects\mirofish\backend\app\services\report_agent.py:35` - Class 'ReportLogger' is a God Object (business_logic context): Method count (16) exceeds business_logic threshold (15); Business logic class violates Single Responsibility Principle

## Tool Limitations

- Connascence currently analyzes Python files only; non-Python coupling is not covered.
- Source-bearing fields and literal values were stripped or redacted before writing artifacts.
- Excluded directories and sensitive data patterns were not staged into the scan mirror.

## Next Cleanup Recommendations

### 1. Quick Wins
- Add type annotations at public function boundaries with the highest CoT counts.
- Replace repeated or magic literals with named constants or configuration keys.

### 2. Medium Refactors
- Convert high-parameter functions to keyword-only APIs or parameter objects.
- Split complex functions and consolidate duplicated algorithmic branches.
- Start with the top files by violation count and keep each change behavior-preserving.

### 3. Large Architectural Work
- Split god objects into cohesive classes around stable domain responsibilities.
- Use module or service boundaries to isolate recurring high-count hotspots.
