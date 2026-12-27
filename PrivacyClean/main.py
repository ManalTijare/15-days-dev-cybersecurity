"""PrivacyClean: offline, menu-driven sensitive information masking."""

from pathlib import Path

from src.detector import summarize
from src.file_handler import DocumentError, SAMPLE_NAMES, load_sample, load_text, save_masked
from src.masker import mask_text
from src.utils import print_summary, read_multiline, safe_preview

MENU = """
1. Analyze Text
2. Analyze Text File
3. Mask Sensitive Information
4. View Detection Summary
5. Save Masked Text
6. Load Sample Document
7. Exit
"""


def main() -> None:
    """Manage the current document and its derived masked result."""
    print("=" * 46)
    print("PrivacyClean | Sensitive Information Masking")
    print("Offline learning tool. Use fictional data for practice.")
    print("Only supported emails and phone numbers are masked.")
    print("Load or enter text, mask it, then save the result.")
    print("=" * 46)

    current_text = None
    masked = None
    summary = None

    while True:
        print(MENU)
        try:
            choice = input("Choose an option: ").strip()

            if choice in ("1", "2", "6"):
                # Discard prior document state before attempting a new load.
                current_text = masked = summary = None
                if choice == "1":
                    current_text = read_multiline()
                elif choice == "2":
                    path = Path(input("Local .txt path: ").strip().strip('"'))
                    current_text = load_text(path)
                else:
                    for number, name in enumerate(SAMPLE_NAMES, 1):
                        print(f"{number}. {name}")
                    selected = input("Sample number: ").strip()
                    if selected not in ("1", "2", "3", "4"):
                        raise DocumentError("Invalid sample number.")
                    current_text = load_sample(int(selected))
                summary = summarize(current_text)
                print("Document analyzed successfully.")
                print_summary(summary)
            elif choice == "3":
                if current_text is None:
                    raise DocumentError("No active document. Analyze text first.")
                masked = mask_text(current_text)
                print("\nMasked Preview (unsupported information may remain):")
                print(safe_preview(masked))
            elif choice == "4":
                if summary is None:
                    raise DocumentError("No active document. Analyze text first.")
                print_summary(summary)
            elif choice == "5":
                if masked is None:
                    raise DocumentError("Mask the active document before saving.")
                path = save_masked(masked)
                print(f"Saved masked document: output/{path.name}")
            elif choice == "7":
                print("Goodbye. Review sanitized files before sharing.")
                return
            else:
                print("Invalid menu choice. Enter a number from 1 to 7.")
        except DocumentError as error:
            print(f"Error: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            return


if __name__ == "__main__":
    main()
