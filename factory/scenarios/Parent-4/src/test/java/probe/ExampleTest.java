// SPDX-License-Identifier: Apache-2.0
package probe;

import org.junit.jupiter.api.Test;
import java.lang.management.ManagementFactory;
import static org.junit.jupiter.api.Assertions.assertEquals;

class ExampleTest {
    @Test void exercise() {
        var args = ManagementFactory.getRuntimeMXBean().getInputArguments();
        System.out.println("fork arguments " + args);
        assertEquals(1, Example.unit());
    }
}
