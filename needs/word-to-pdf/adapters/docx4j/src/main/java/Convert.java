import java.io.*;
import org.docx4j.Docx4J;
import org.docx4j.openpackaging.packages.WordprocessingMLPackage;

public class Convert {
    public static void main(String[] a) throws Exception {
        try (OutputStream out = new FileOutputStream(a[1])) {
            Docx4J.toPDF(WordprocessingMLPackage.load(new File(a[0])), out);
        }
    }
}
