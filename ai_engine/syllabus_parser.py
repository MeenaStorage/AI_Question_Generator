import re


class SyllabusParser:
    """
    Splits extracted syllabus text into individual units.
    """

    @staticmethod
    def split_into_units(text):

        pattern = re.compile(
            r"(UNIT\s+[IVX0-9]+.*?)(?=UNIT\s+[IVX0-9]+|$)",
            re.IGNORECASE | re.DOTALL,
        )

        matches = pattern.findall(text)

        units = []

        for index, block in enumerate(matches, start=1):

            lines = [line.strip() for line in block.splitlines() if line.strip()]

            if len(lines) > 1:
                title = lines[1]
            else:
                title = f"Unit {index}"

            units.append(
                {
                    "unit_no": index,
                    "title": title,
                    "content": block,
                }
            )

        return {"units": units}