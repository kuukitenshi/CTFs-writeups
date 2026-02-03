#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

// #define BUF_SIZE 128
#define BUF_SIZE 64

void init() {
	setvbuf(stdin,  NULL, _IONBF, 0);
	setvbuf(stdout,  NULL, _IONBF, 0);
}

void get_flag() {
    system("/bin/sh");
}

void canary_down() {
    char buf[BUF_SIZE] = {0};

    printf("Alert: Canary '%p' is dead!! Leave the mine!\n", ((int*) buf)[BUF_SIZE/sizeof(int)]);
    read(0, buf, 128);
    printf("Alert: %s\n", buf);
}

int main() {
    init();
    canary_down();
}



// Vulnerabilidade: O programa declara char buf[BUF_SIZE] com BUF_SIZE = 64, mas chama read(0, buf, 128). Ou seja, lê até 128 bytes para um buffer de 64 — overflow de stack claro.
// Leak: Antes do read, a função canary_down() imprime ((int*) buf)[BUF_SIZE/sizeof(int)] — isso lê e imprime 4 bytes imediatamente após o buffer (o “slot” logo a seguir à área de buf). Isso vaza conteúdo da stack adjacente ao buffer (o autor chama isso de "canary").
// Função alvo: Existe get_flag() que chama system("/bin/sh"). Se o atacante controlar o return address para apontar para get_flag, obtém shell.

