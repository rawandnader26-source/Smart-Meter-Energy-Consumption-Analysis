import org.apache.hadoop.streaming.StreamJob;

public class EnergyDriver {
    public static void main(String[] args) throws Exception {
        String[] options = {
            "-input", "/user/cloudera/smart_meter/Marrakech_Energy.csv",
            "-output", "/user/cloudera/smart_meter_driver_output",
            "-mapper", "mapper.py",
            "-reducer", "reducer.py",
            "-file", "mapper.py",
            "-file", "reducer.py"
        };
        System.exit(new StreamJob().run(options));
    }
}
