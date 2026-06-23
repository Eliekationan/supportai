def extract_text(message):

    content = message.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):

        texts = []

        for block in content:

            if isinstance(block, dict):
                if block.get("type") == "text":
                    texts.append(
                        block.get("text", "")
                    )

        return "\n".join(texts)

    return str(content)