# Post 3: Word to PDF, for the Rust community

**Where it fits:** r/rust. Tell the author of docxide-pdf first, and check the rules.

**Title:** A Rust crate with 36 stars did Word to PDF as well as docx4j, and much faster

I tested eight ways to turn a .docx into a PDF without Word or LibreOffice on the machine. The six files have merged cells, two columns, a page that turns landscape, headers and Arabic text. The reference is LibreOffice's own output.

| Tool | Text | Table rows | Right page count | Likeness to reference | Seconds |
|---|--:|--:|--:|--:|--:|
| docxide-pdf | 46/46 | 49/49 | 6/6 | 96.9% | 0.02 |
| docx4j | 46/46 | 49/49 | 6/6 | 96.7% | 3.2 |
| topdf | 46/46 | 49/49 | 6/6 | 92.4% | 0.17 |
| ReamKit | 46/46 | 49/49 | 6/6 | 85.5% | 0.60 |
| office2pdf | 46/46 | 49/49 | 6/6 | 81.5% | 0.08 |
| dxpdf | 46/46 | 49/49 | 6/6 | 51.9% | 0.21 |
| Ream | 46/46 | 49/49 | 5/6 | 39.9% | 0.06 |
| XDocReport | 46/46 | 49/49 | 5/6 | 38.7% | 0.97 |

docxide-pdf (36 stars) and docx4j (2,389 stars) are level on quality. docxide-pdf takes 0.02 seconds a file and docx4j 3.2, though part of that is Java starting up, so a long-running server would narrow the gap.

Two cautions. LibreOffice's rendering is the reference, not Word's. And the likeness score is strict: dxpdf's pages look right to me, but several sit a few millimetres higher, and that costs it a lot.

Every PDF: https://github.com/Divij-Bhoj/actuallyworks/tree/main/needs/word-to-pdf
