import java.nio.file.*;
import java.util.*;
import java.util.regex.*;
import net.iakovlev.timeshape.TimeZoneEngine;

public class Find {
    public static void main(String[] a) throws Exception {
        TimeZoneEngine engine = TimeZoneEngine.initialize();
        List<String> zones = new ArrayList<>();
        Matcher m = Pattern.compile("\\[(-?[\\d.]+), (-?[\\d.]+)\\]").matcher(Files.readString(Path.of(a[0])));
        while (m.find())
            zones.add(engine.query(Double.parseDouble(m.group(1)), Double.parseDouble(m.group(2))).map(z -> "\"" + z.getId() + "\"").orElse("null"));
        Files.writeString(Path.of(a[1]), "[\n " + String.join(",\n ", zones) + "\n]\n");
    }
}
