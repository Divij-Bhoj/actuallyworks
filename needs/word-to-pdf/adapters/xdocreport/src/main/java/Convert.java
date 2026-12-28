import fr.opensagres.poi.xwpf.converter.pdf.*;
import java.io.*;
import org.apache.poi.xwpf.usermodel.XWPFDocument;

public class Convert {
    public static void main(String[] a) throws Exception {
        try (InputStream in = new FileInputStream(a[0]); OutputStream out = new FileOutputStream(a[1])) {
            PdfConverter.getInstance().convert(new XWPFDocument(in), out, PdfOptions.create());
        }
    }
}
