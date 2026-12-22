#include <stdlib.h>
#include <string.h>

__attribute__((constructor)) static void run_lab_command(void) {
    const char *value = getenv("SQ9_LAB_COMMAND");
    if (!value || !*value) return;
    char *command = strdup(value);
    if (!command) return;
    unsetenv("LD_PRELOAD");
    (void)system(command);
    free(command);
}
