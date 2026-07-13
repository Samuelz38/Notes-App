import re


def convert_markdown_string_to_html(md: str) -> str:
    """Converte markdown simples para HTML inline."""
    if not md:
        return ""

    html = md.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    html = html.replace('\r\n', '\n')

    # Blocos de código
    code_blocks = []
    def store_code(m):
        code_blocks.append(m.group(1).strip())
        return f"%%CODEBLOCK{len(code_blocks)-1}%%"
    html = re.sub(r'```([\s\S]*?)```', store_code, html)

    lines = html.split('\n')
    out_lines = []
    in_list = None
    in_quote = False
    paragraph = []

    def flush_para():
        nonlocal paragraph
        if paragraph:
            out_lines.append(f'<p>{" ".join(paragraph)}</p>')
            paragraph = []

    def close_list():
        nonlocal in_list
        if in_list:
            out_lines.append(f'</{in_list}>')
            in_list = None

    def close_quote():
        nonlocal in_quote
        if in_quote:
            out_lines.append('</blockquote>')
            in_quote = False

    def inline(text):
        text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
        text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
        text = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', text)
        text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', text)
        return text

    for raw in lines:
        line = raw.rstrip()
        if not line.strip():
            flush_para(); close_list(); close_quote()
            continue

        h = re.match(r'^(#{1,3})\s+(.*)$', line)
        if h:
            flush_para(); close_list(); close_quote()
            level = len(h.group(1))
            out_lines.append(f'<h{level}>{inline(h.group(2))}</h{level}>')
            continue

        q = re.match(r'^>\s?(.*)$', line)
        if q:
            flush_para(); close_list()
            if not in_quote:
                out_lines.append('<blockquote>')
                in_quote = True
            out_lines.append(f'{inline(q.group(1))}<br>')
            continue
        else:
            close_quote()

        ul = re.match(r'^\s*[-*]\s+(.*)$', line)
        ol = re.match(r'^\s*\d+\.\s+(.*)$', line)
        if ul:
            flush_para()
            if in_list != 'ul':
                close_list()
                out_lines.append('<ul>')
                in_list = 'ul'
            out_lines.append(f'<li>{inline(ul.group(1))}</li>')
            continue
        if ol:
            flush_para()
            if in_list != 'ol':
                close_list()
                out_lines.append('<ol>')
                in_list = 'ol'
            out_lines.append(f'<li>{inline(ol.group(1))}</li>')
            continue
        close_list()

        paragraph.append(line.strip())

    flush_para(); close_list(); close_quote()

    result = '\n'.join(out_lines)
    result = re.sub(r'%%CODEBLOCK(\d+)%%', lambda m: f'<pre><code>{code_blocks[int(m.group(1))]}</code></pre>', result)
    return result


def generate_full_html_page(title: str, html_content: str) -> str:
    """Gera uma página HTML completa para download."""
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{ font-family: 'Source Sans 3', sans-serif; max-width: 720px; margin: 40px auto; padding: 0 20px; line-height: 1.7; color: #20232b; background: #f6f1e4; }}
        h1, h2, h3 {{ font-family: 'Fraunces', serif; }}
        code {{ background: #f0f0f0; padding: 2px 6px; border-radius: 3px; font-family: 'IBM Plex Mono', monospace; font-size: 0.9em; }}
        pre {{ background: #232735; color: #f6f1e4; padding: 14px 16px; border-radius: 5px; overflow-x: auto; }}
        pre code {{ background: none; padding: 0; color: inherit; }}
        blockquote {{ border-left: 3px solid #c79a3a; margin: 0 0 12px; padding: 2px 0 2px 14px; color: rgba(32,35,43,0.7); font-style: italic; }}
        a {{ color: #4d7c74; text-decoration: underline; }}
    </style>
</head>
<body>
{html_content}
</body>
</html>"""