import os


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    output_path = os.path.join(output_dir, "entry.txt")
    text = (
        "It works on my machine - and until someone buys me a machine that behaves "
        "exactly like mine, that is a you problem, not a me problem.\n"
    )
    with open(temporary_path, "wb") as output:
        output.write(text.encode("ascii"))
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
