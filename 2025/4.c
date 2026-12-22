#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

bool is_reachable(
    char **lines, int lines_len, int width, int i, int j
) {
    if (lines[i][j] != '@') {
        return false;
    }

    int adjacent_count = 0;

    for (int y = -1; y < 2; y++) {
        for (int x = -1; x < 2; x++) {
            int yy = y + i;
            int xx = x + j;

            if (
                (x || y) &&
                yy >= 0 && yy < lines_len &&
                xx >= 0 && xx < width &&
                lines[yy][xx] == '@'
            ) {
                adjacent_count++;
            }
        }
    }

    return adjacent_count < 4;
}

int count_reachable(char **lines, int lines_len, int width) {
    int reachable = 0;

    for (int i = 0; i < lines_len; i++) {
        for (int j = 0; j < width; j++) {
            if (is_reachable(lines, lines_len, width, i, j)) {
                reachable++;
            }
        }
    }

    return reachable;
}

void remove_reachable(char **lines, int lines_len, int width) {
    bool reachable_coords[lines_len][width] = {};

    for (int i = 0; i < lines_len; i++) {
        for (int j = 0; j < width; j++) {
            if (is_reachable(lines, lines_len, width, i, j)) {
                reachable_coords[i][j] = true;
            }
        }
    }

    for (int i = 0; i < lines_len; i++) {
        for (int j = 0; j < width; j++) {
            if (reachable_coords[i][j]) {
                lines[i][j] = '.';
            }
        }
    }
}

int main() {
    int max_width = 150;
    int width = max_width;
    char line[width];
    int lines_len = 0;
    FILE *fp;
    char **lines = malloc(sizeof(*lines));

    if (!(fp = fopen("4.txt", "r"))) {
        perror("couldn't open '4.txt'");
        return 1;
    }

    while (fgets(line, max_width, fp)) {
        int len = strlen(line);
        line[len-1] = '\0';
        width = len - 1;
        lines_len++;
        lines = realloc(lines, lines_len * sizeof(*lines));
        lines[lines_len-1] = malloc(width + 1);
        strcpy(lines[lines_len-1], line);
    }

    fclose(fp);
    int reachable = count_reachable(lines, lines_len, width);
    printf("%d\n", reachable);

    int total = 0;
    for (;;) {
        int reachable = count_reachable(lines, lines_len, width);
        total += reachable;
        remove_reachable(lines, lines_len, width);

        if (reachable == 0) {
            break;
        }
    }

    for (int i = 0; i < lines_len; i++) {
        free(lines[i]);
    }

    free(lines);
    printf("%d\n", total);
    return 0;
}
