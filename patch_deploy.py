from pathlib import Path
p = Path(".render_app/finance-reporting-diagnostic/app.py")
lines = p.read_text(encoding="utf-8").splitlines()
for i, line in enumerate(lines):
    if "return self.send_html(page('Draft generated'" in line:
        lines[i:i+1] = [
            "                quality_text = ', '.join(summary['quality_flags']) or 'No obvious blank or duplicate row issues detected.'",
            """                return self.send_html(page('Draft generated', f'<div class="card"><h1>Diagnostic draft generated</h1><p>{summary["rows"]} rows, {summary["columns"]} columns.</p><p>Quality flags: {esc(quality_text)}</p><p>Your draft is queued for human review before delivery.</p></div>'))"""
        ]
        break
else:
    raise SystemExit("Expected broken Draft generated line was not found; refusing to deploy an unpatched app.")
p.write_text("\n".join(lines) + "\n", encoding="utf-8")
compile(p.read_text(encoding="utf-8"), str(p), "exec")
print("Patched and syntax-checked application.")
