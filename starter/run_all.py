"""
run_all.py
==========
Run this script from inside the starter/ folder:

    cd starter
    python run_all.py YOUR_OPENAI_API_KEY_HERE

It will:
  1. Create a .env file with your API key and base URL
  2. Run all 7 Phase 1 test scripts, saving output to outputs/
  3. Run the Phase 2 agentic workflow, saving output to outputs/
"""

import os
import sys
import subprocess
from pathlib import Path


def create_env_file(api_key: str, folder: Path):
    """Write .env file with the OpenAI API key and base URL into the given folder."""
    env_path = folder / ".env"
    env_path.write_text(
        f"OPENAI_API_KEY={api_key}\n"
        f"OPENAI_BASE_URL=https://openai.vocareum.com/v1\n"
    )
    print(f"  [OK] .env created at {env_path}")


def run_script(script_path: Path, output_path: Path, cwd: Path):
    """Run a Python script, save stdout+stderr to a .txt file, and print live."""
    print(f"\n{'='*60}")
    print(f"  Running: {script_path.name}")
    print(f"  Output : {output_path}")
    print(f"{'='*60}")

    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=str(cwd),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )

    combined = result.stdout
    if result.stderr:
        combined += "\n--- STDERR ---\n" + result.stderr

    output_path.write_text(combined, encoding="utf-8")
    print(combined)

    if result.returncode != 0:
        print(f"  [WARNING] Script exited with code {result.returncode}")
    else:
        print(f"  [DONE] Output saved to {output_path.name}")

    return result.returncode


def main():
    if len(sys.argv) < 2:
        print("\nUsage:  python run_all.py YOUR_OPENAI_API_KEY\n")
        print("Example: python run_all.py voc-00000000000000000000000000000000abcd.12345678")
        sys.exit(1)

    api_key = sys.argv[1].strip()

    # Resolve paths relative to this script's location
    base = Path(__file__).parent
    phase1 = base / "phase_1"
    phase2 = base / "phase_2"
    outputs = base / "outputs"
    outputs.mkdir(exist_ok=True)

    print("\n" + "="*60)
    print("  AGENTIC TOOLKIT - Full Run Script")
    print("="*60)

    # Step 1: Write .env files in both phases
    print("\n[1/3] Writing .env files...")
    create_env_file(api_key, phase1)
    create_env_file(api_key, phase2)

    # Step 2: Run Phase 1 test scripts
    phase1_scripts = [
        ("direct_prompt_agent.py",             "direct_prompt_output.txt"),
        ("augmented_prompt_agent.py",           "augmented_prompt_output.txt"),
        ("knowledge_augmented_prompt_agent.py", "knowledge_augmented_output.txt"),
        ("rag_knowledge_prompt_agent.py",       "rag_output.txt"),
        ("evaluation_agent.py",                 "evaluation_output.txt"),
        ("routing_agent.py",                    "routing_output.txt"),
        ("action_planning_agent.py",            "action_planning_output.txt"),
    ]

    print("\n[2/3] Running Phase 1 test scripts...")
    failed = []
    for script_name, out_name in phase1_scripts:
        rc = run_script(
            script_path=phase1 / script_name,
            output_path=outputs / out_name,
            cwd=phase1,
        )
        if rc != 0:
            failed.append(script_name)

    # Step 3: Run Phase 2 workflow
    print("\n[3/3] Running Phase 2 agentic workflow (this may take 2-5 minutes)...")
    rc = run_script(
        script_path=phase2 / "agentic_workflow.py",
        output_path=outputs / "workflow_output.txt",
        cwd=phase2,
    )
    if rc != 0:
        failed.append("agentic_workflow.py")

    # Summary
    print("\n" + "="*60)
    print("  SUMMARY")
    print("="*60)
    print(f"\n  Output files saved in: {outputs.resolve()}\n")

    all_outputs = [f for _, f in phase1_scripts] + ["workflow_output.txt"]
    for fname in all_outputs:
        fpath = outputs / fname
        status = "[OK]" if fpath.exists() and fpath.stat().st_size > 0 else "[MISSING]"
        print(f"  {status}  {fname}")

    if failed:
        print(f"\n  [WARNING] {len(failed)} script(s) had errors: {', '.join(failed)}")
        print("     Check the corresponding .txt file in outputs/ for details.")
    else:
        print("\n  All scripts completed successfully!")

    print()


if __name__ == "__main__":
    main()
