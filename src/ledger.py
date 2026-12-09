"""The ledger: every published number, drawn as a chart. Edit LEDGER below and run python3 src/build.py.

Engine rows are drawn as the difference from the engine named on the row, positive = better for us (faster, more
throughput, lower latency), on one shared axis. `lo`/`hi` give a range (two concurrency levels, say); a single
number sets both. Anything beyond the axis (a 2x gap, say) is clipped with a break mark and labelled in words.
Rows are never edited once published; add new ones."""
from html import escape

AXIS = 60          # the chart runs from -AXIS% to +AXIS%
TICKS = (-50, -25, 0, 25, 50)

ENGINE = [
    ("9 Oct 2026", "Time to first token, 52-token prompt", "llama.cpp", "Apple M5, 24 GB", 28.75, 28.75, "114 vs 160 ms",
     "114 ms against 160 ms: the first token arrives 29 % sooner."),
    ("9 Oct 2026", "Aggregate tokens/s, 16 conversations", "llama.cpp", "Apple M5, 24 GB", 13.8, 13.8, "+13.8 %", "13.8 % more tokens per second across 16 conversations."),
    ("9 Oct 2026", "Aggregate tokens/s, 4 conversations", "llama.cpp", "Apple M5, 24 GB", -3.8, -3.8, "−3.8 %", "3.8 % fewer tokens per second with 4 conversations."),
    ("1 Nov 2026", "Total tokens/s, 1 to 8 chats, Qwen 3.5 35B (superseded)", "Ollama 0.40.3", "Apple M5, 24 GB", 13.3, 160, "+13 % to 2.6×",
     "56 against 50 tokens per second with one chat, 123 against 47 with eight. Ollama 0.40.3 ran this model one chat at a time, so its total stayed flat. One short prompt, one run at each count. Superseded: newer Ollama releases run this model with several chats at once, so this gap no longer holds."),
    ("1 Nov 2026", "Total tokens/s, 1 to 8 chats, Qwen 3.5 35B", "MLX, its own 3-bit weights", "Apple M5, 24 GB", -15.2, -33.9, "−15 to −34 %",
     "56 against 66 tokens per second with one chat, 123 against 160 with eight. MLX ran its own 3-bit weights, not the same file. One short prompt, one run at each count."),
    ("25 Nov 2026", "Aggregate tokens/s, 8 and 16 chats, Llama 3.1 8B and Qwen 2.5 7B", "llama.cpp b12723", "RTX 5070 Ti", 17.1, 35.7, "+17 to +36 %",
     "+17.2 % and +17.1 % at 8 chats, +31.3 % and +35.7 % at 16, on the same GGUF files. Within noise with one chat."),
    ("25 Nov 2026", "Time to first token, p99, one chat", "llama.cpp b12723", "RTX 5070 Ti", -33.2, -35.4, "33–35 % higher",
     "Tail time to first token 33 to 35 % higher with one chat, on both models."),
    ("25 Nov 2026", "Fixed pp512/tg128, 8 and 16 sequences", "llama.cpp b12723", "RTX 5070 Ti", -10, -16, "−10 to −16 %",
     "In llama.cpp's own fixed shape, 10 to 16 % slower at 8 and 16 sequences. Within noise at 1 and 4."),
    ("25 Nov 2026", "Aggregate tokens/s, 8 and 16 chats", "Ollama 0.40.18", "RTX 5070 Ti", 46, 76, "+46 to +76 %",
     "46 to 76 % more tokens per second at 8 and 16 chats on both models, over localhost HTTP. Within noise with one chat."),
    ("25 Nov 2026", "Aggregate tokens/s, multi-turn chats at 4 and 8", "vLLM 0.34.0, AWQ weights", "RTX 5070 Ti", -6.2, -10.6, "−6 to −11 %",
     "−6.2 % at 4 chats and −10.6 % at 8. vLLM ran AWQ INT4 weights, not the same file."),
    ("25 Nov 2026", "Time per output token, p99, 8 and 16 chats", "llama.cpp b12723", "RTX 5070 Ti", 57.3, 63.9, "57–64 % lower",
     "Tail time per output token 57.3 to 63.9 % lower at 8 and 16 chats, on both models."),
    ("25 Nov 2026", "Time to first token, p99, 8 and 16 chats", "llama.cpp b12723", "RTX 5070 Ti", -7.2, -19.4, "7–19 % higher",
     "+16.8 % and +19.4 % at 8 chats on the two models, +7.2 % at 16 on Llama 3.1 8B; within noise at 16 on Qwen 2.5 7B."),
    ("25 Nov 2026", "Time to first token, p99, 16 chats", "Ollama 0.40.18", "RTX 5070 Ti", -38.4, -38.4, "38 % higher",
     "1,821 against 1,316 ms on Qwen 2.5 7B. Within noise on Llama 3.1 8B, and within noise on both models with one chat and at 8."),
    ("25 Nov 2026", "Time to first token, p99, 1, 4 and 8 chats", "vLLM 0.34.0, AWQ weights", "RTX 5070 Ti", -6.1, -268.9, "6 % to 3.7× higher",
     "+268.9 % with one chat (set by one 859 ms cold first turn; the second run alone was about +42 %), +111.1 % at 4, +6.1 % at 8, on Llama 3.1 8B. vLLM ran AWQ INT4 weights, not the same file."),
    ("25 Nov 2026", "Time to first token, p50, 8 chats", "vLLM 0.34.0, AWQ weights", "RTX 5070 Ti", 13.2, 13.2, "13 % lower",
     "Median first token 13.2 % sooner at 8 chats on Llama 3.1 8B; 8.4 % later with one chat. vLLM ran AWQ INT4 weights, not the same file."),
    ("28 Nov 2026", "Aggregate tokens/s, 1, 4 and 8 chats, Qwen 3.5 35B", "llama.cpp b12723, same file", "RTX 5070 Ti", 7.2, 32.3, "+7 to +32 %",
     "172.5 against 130.4 tokens per second with one chat, 331.5 against 262.4 at 4 and 330.5 against 308.4 at 8. The same Q3_K_M file; llama.cpp with --n-cpu-moe 3, its fastest setting measured (its 1- and 4-chat runs from 27 Nov, same machine); Larch with its defaults."),
]

ARCHIVE = [  # rows a newer measurement of the same thing on the same machine replaced; kept exactly as published
    ("17 Oct 2026", "Aggregate tokens/s, 8 and 16 chats, Llama 3.1 8B", "llama.cpp", "RTX 5070 Ti", 12.7, 15.1, "+12.7 to +15.1 %", "+12.7 % at 8 chats, +15.1 % at 16."),
    ("17 Oct 2026", "Time per output token, p99, 8 and 16 chats", None, "RTX 5070 Ti", 42, 50, "42–50 % lower", "Tail time per output token 42 to 50 % lower."),
    ("17 Oct 2026", "Time to first token, p99, 8 and 16 chats", None, "RTX 5070 Ti", -16, -46, "16–46 % higher", "Tail time to first token 16 to 46 % higher under load. This is what we are fixing first."),
    ("17 Oct 2026", "Single chat, time to first token", "Ollama 0.40.1", "RTX 5070 Ti", -100, -150, "2.0–2.5× slower", "With one chat, the first token takes 2.0 to 2.5 times as long."),
    ("17 Oct 2026", "Aggregate tokens/s, 8 and 16 chats", "Ollama 0.40.1", "RTX 5070 Ti", 20, 49, "+20 to +49 %", "20 % to 49 % more tokens per second at 8 and 16 chats."),
    ("23 Oct 2026", "Aggregate tokens/s, 4, 8 and 16 chats", "vLLM, AWQ weights", "RTX 5070 Ti", -5.9, -16.8, "−5.9 to −16.8 %", "−16.8 % at 4 chats, −10.5 % at 8, −5.9 % at 16: the gap closes as concurrency rises."),
    ("23 Oct 2026", "Time to first token, p50", "vLLM, AWQ weights", "RTX 5070 Ti", 31, 31, "up to 31 % lower", "Median time to first token up to 31 % lower."),
    ("27 Nov 2026", "Aggregate tokens/s, one chat, Qwen 3.5 35B", "llama.cpp b12723", "RTX 5070 Ti", 4.3, 4.3, "+4.3 %",
     "136.0 against 130.4 tokens per second, llama.cpp with --n-cpu-moe 3. Tail time to first token is 36 % higher."),
    ("27 Nov 2026", "Aggregate tokens/s, 4 and 8 chats, Qwen 3.5 35B", "llama.cpp b12723", "RTX 5070 Ti", -5.7, -19.9, "−6 to −20 %",
     "246.0 against 260.9 tokens per second at 4 chats and 246.1 against 307.2 at 8, llama.cpp with --n-cpu-moe 3."),
]

AGENT = [  # wrong tool chosen over 200 prompts, lower is better
    ("16 Oct 2026", "Qwen3-8B", "Apple M5", 2.5),
    ("16 Oct 2026", "Llama 3.1 8B", "Apple M5", 24.0),
]


# Where each row's method, commands and raw data are: a write-up in the Larch repository, pinned to a commit
# so the link keeps working. Keyed by (date, the engine named on the row); a row with no entry has no write-up
# in the repository and shows a dash.
RESULTS = "https://github.com/Arkaya-Labs/Larch/blob/1ad15c788bb786038714ea6f8f4d9f38988f2a33/bench/results/"
RESULTS_DIR = "https://github.com/Arkaya-Labs/Larch/tree/dev/bench/results"
SOURCES = {
    ("9 Oct 2026", "llama.cpp"): "mac-m1-metal-perf.md",
    ("17 Oct 2026", "llama.cpp"): "final-sweep-2026-10-17.md",
    ("17 Oct 2026", None): "final-sweep-2026-10-17.md",
    ("17 Oct 2026", "Ollama 0.40.1"): "final-sweep-2026-10-17.md",
    ("23 Oct 2026", "vLLM, AWQ weights"): "vllm-5070ti-2026-10-23.md",
    ("25 Nov 2026", "llama.cpp b12723"): "fresh-sweep-2026-11-25.md",
    ("25 Nov 2026", "Ollama 0.40.18"): "fresh-sweep-2026-11-25.md",
    ("25 Nov 2026", "vLLM 0.34.0, AWQ weights"): "fresh-sweep-2026-11-25.md",
    ("27 Nov 2026", "llama.cpp b12723"): "35b-all-chats-2026-11-27.md",
    ("28 Nov 2026", "llama.cpp b12723, same file"): "35b-moe-kernel-2026-11-28.md",
}


def source(date, vs):
    f = SOURCES.get((date, vs))
    return f'<a href="{RESULTS}{f}">{escape(f)}</a>' if f else "—"


def pos(v):  # percent along the track, 0..100
    v = max(-AXIS, min(AXIS, v))
    return 50 + v / AXIS * 50


def engine_row(date, what, vs, machine, lo, hi, label, detail):
    a, b = sorted((lo, hi), key=abs)                     # a: nearer zero, b: further
    side = "win" if b > 0 else "loss"
    clipped = abs(b) > AXIS
    near, far = pos(a), pos(b)
    zero = 50.0
    # solid from the nearer to the further value; a faint lead from zero to the nearer value when it is a range
    left, right = (min(zero, far), max(zero, far))
    ranged = a != b and abs(a) <= AXIS               # a range whose near end is on the axis
    solid_l, solid_r = (min(near, far), max(near, far)) if ranged else (left, right)
    meta = " · ".join(x for x in ((f"vs {vs}" if vs else None), machine, date) if x)
    tip = f"{what}{' vs ' + vs if vs else ''} · {machine} · {date}. {detail}"
    lead = (f'<span class="lg-lead {side}" style="left:{left:.2f}%;width:{right - left:.2f}%"></span>' if ranged else "")
    bar = f'<span class="lg-bar {side}{" clip" if clipped else ""}" style="left:{solid_l:.2f}%;width:{solid_r - solid_l:.2f}%"></span>'
    brk = '<span class="lg-break" aria-hidden="true"></span>' if clipped else ""
    return (f'<div class="lg-row" tabindex="0" data-tip="{escape(tip)}" aria-label="{escape(tip)}">'
            f'<div class="lg-label"><span class="lg-what">{escape(what)}</span><span class="lg-meta">{escape(meta)}</span></div>'
            f'<div class="lg-track">{lead}{bar}{brk}</div>'
            f'<div class="lg-value {side}">{"<i aria-hidden=true>" + ("▲" if side == "win" else "▼") + "</i>"}{escape(label)}</div></div>')


def axis_row():
    ticks = "".join(f'<span class="lg-tick{" zero" if t == 0 else ""}" style="left:{pos(t):.2f}%">{("+" if t > 0 else "") + str(t).replace("-", "−")}%</span>' for t in TICKS)
    return f'<div class="lg-row lg-axis" aria-hidden="true"><div></div><div class="lg-track">{ticks}</div><div></div></div>'


def grid():
    return "".join(f'<span class="lg-grid{" zero" if t == 0 else ""}" style="--at:{pos(t) / 100:.4f}"></span>' for t in TICKS)


def agent_rows():
    top = 30
    rows = []
    for date, model, machine, v in AGENT:
        tip = f"Wrong tool chosen on 200 prompts with {model} · {machine} · {date}: {v:g} %."
        rows.append(f'<div class="lg-row lg-plain" tabindex="0" data-tip="{escape(tip)}" aria-label="{escape(tip)}">'
                    f'<div class="lg-label"><span class="lg-what">{escape(model)}</span><span class="lg-meta">{machine} · {date}</span></div>'
                    f'<div class="lg-track"><span class="lg-bar ink" style="left:0;width:{v / top * 100:.2f}%"></span></div>'
                    f'<div class="lg-value">{v:g} %</div></div>')
    return "".join(rows)


def table():
    """The same numbers as a plain table, for anyone who wants them exactly (and for screen readers)."""
    r = ['<table><thead><tr><th>Date</th><th>Measured</th><th>Against</th><th>Result</th><th>Machine</th><th>Write-up</th></tr></thead><tbody>']
    for date, what, vs, machine, lo, hi, label, _ in ENGINE + ARCHIVE:
        r.append(f'<tr><td>{date}</td><td>{escape(what)}</td><td>{escape(vs or "—")}</td><td>{escape(label)}</td><td>{escape(machine)}</td><td>{source(date, vs)}</td></tr>')
    for date, model, machine, v in AGENT:
        r.append(f'<tr><td>{date}</td><td>Wrong tool chosen, 200 prompts, {escape(model)}</td><td>—</td><td>{v:g} %</td><td>{machine}</td><td>—</td></tr>')
    r.append('</tbody></table>')
    return "".join(r)


def ledger():
    eng = "".join(engine_row(*row) for row in ENGINE)
    old = "".join(engine_row(*row) for row in ARCHIVE)
    return f'''<section class="ark-section ledger" id="ledger" aria-labelledby="ledger-title">
  <div class="ark-head">
    <div class="ark-eyebrow">EVERY PUBLISHED NUMBER</div>
    <h2 id="ledger-title">All benchmark results</h2>
    <p class="lede">Every result we've published against llama.cpp, Ollama, vLLM and MLX, on consumer hardware. A row says so when the other engine used different weights. Results where Larch is slower are included, and published numbers are never edited. The method, commands and raw data are in the <a href="{RESULTS_DIR}">Larch repository</a>, and the table below links each row to its write-up.</p>
  </div>
  <div class="lg">
    <div class="lg-group">
      <div class="lg-gh"><h3>Speed and throughput</h3><p>Difference from the engine named on each row. Right of centre is better for Larch.</p>
        <div class="lg-legend"><span><i class="sw win"></i>Larch ahead</span><span><i class="sw loss"></i>Larch behind</span><span><i class="sw lead"></i>range across concurrency</span></div></div>
      <div class="lg-plot">{grid()}{eng}</div>
      {axis_row()}
      <details class="lg-archive"><summary>Earlier measurements</summary>
        <p>Replaced by newer runs of the same measurement on the same machine. Kept as published.</p>
        <div class="lg-plot">{grid()}{old}</div>
        {axis_row()}
      </details>
    </div>
    <div class="lg-group">
      <div class="lg-gh"><h3>Tool choice</h3><p>Wrong tool chosen over 200 prompts. Shorter is better.</p></div>
      <div class="lg-plot plain">{agent_rows()}</div>
    </div>
    <div class="lg-group">
    </div>
    <details class="lg-table"><summary>Show the numbers as a table</summary><div class="table-wrap">{table()}</div></details>
    <p class="lg-foot">The slow first token under load is the thing we are fixing first. Hover or focus a row for its full figures.</p>
  </div>
  <div class="lg-tip" role="tooltip" hidden></div>
</section>'''
