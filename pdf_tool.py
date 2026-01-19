from pypdf import PdfReader, PdfWriter
import sys

def merge_pdfs(list_of_paths, out_path):
    w = PdfWriter()
    for p in list_of_paths:
        r = PdfReader(p)
        for pg in r.pages:
            w.add_page(pg)
    with open(out_path, "wb") as f:
        w.write(f)

def split_pdf(path, start, end, out_path):
    r = PdfReader(path)
    w = PdfWriter()
    n = len(r.pages)
    if start < 1: start = 1
    if end > n: end = n
    for i in range(start-1, end):
        w.add_page(r.pages[i])
    with open(out_path, "wb") as f:
        w.write(f)

def split_every_page(path, folder_prefix):
    r = PdfReader(path)
    for i, pg in enumerate(r.pages, start=1):
        w = PdfWriter()
        w.add_page(pg)
        name = f"{folder_prefix}_page_{i}.pdf"
        with open(name, "wb") as f:
            w.write(f)

def main():
    print("1 Merge PDFs\n2 Split page range\n3 Split every page")
    ch = input("choose: ").strip()
    if ch == "1":
        raw = input("enter files separated by , : ").strip()
        files = [x.strip() for x in raw.split(",") if x.strip()]
        out = input("output file name: ").strip() or "merged.pdf"
        merge_pdfs(files, out)
        print("done ->", out)
    elif ch == "2":
        p = input("pdf path: ").strip()
        s = int(input("start page (1-indexed): ").strip())
        e = int(input("end page: ").strip())
        out = input("output name: ").strip() or "split.pdf"
        split_pdf(p, s, e, out)
        print("done ->", out)
    elif ch == "3":
        p = input("pdf path: ").strip()
        pref = input("file prefix (eg out): ").strip() or "out"
        split_every_page(p, pref)
        print("done")
    else:
        print("bye")

if __name__ == "__main__":
    main()
