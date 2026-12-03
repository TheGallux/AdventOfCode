#define _XOPEN_SOURCE 500

#include <ctype.h>
#include <dirent.h>
#include <errno.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/stat.h>
#include <sys/wait.h>
#include <unistd.h>

struct options
{
    int year;
    int day;
    bool exemple;
};

void usage()
{
    printf("USAGE: ./aoc --year <int> --day <int> [--exemple]\n");
}

struct options *options_create()
{
    struct options *opt = calloc(1, sizeof(struct options));
    if (opt == NULL)
    {
        return NULL;
    }

    opt->year = -1;
    opt->day = -1;
    opt->exemple = false;

    return opt;
}

struct options *options_parse(int argc, char *argv[])
{
    struct options *opt = options_create();
    if (opt == NULL)
        return NULL;

    for (int i = 1; i < argc; i++)
    {
        if (strcmp(argv[i], "--year") == 0)
        {
            if (++i >= argc)
                goto parse_error;
            opt->year = atoi(argv[i]);
        }
        else if (strcmp(argv[i], "--day") == 0)
        {
            if (++i >= argc)
                goto parse_error;
            opt->day = atoi(argv[i]);
        }
        else if (strcmp(argv[i], "--exemple") == 0)
        {
            opt->exemple = true;
        }
        else
            goto parse_error;
    }

    return opt;

parse_error:
    usage();
    free(opt);
    return NULL;
}

bool options_validate(const struct options *opt)
{
    if (opt->year < 2015 || opt->year > 2026)
    {
        fprintf(stderr, "Invalid year: %d (expected 2015-2026)\n", opt->year);
        return false;
    }

    if (opt->day < 1 || opt->day > 24)
    {
        fprintf(stderr, "Invalid day: %d (expected 1-24)\n", opt->day);
        return false;
    }

    return true;
}

bool input_validate(const struct options *opt)
{
    char path[256];

    snprintf(path, sizeof(path), "%d/src/day%02d.py", opt->year, opt->day);

    FILE *file = fopen(path, "r");

    if (file == NULL)
    {
        fprintf(stderr, "Input file not found: %s\n", path);
        return false;
    }

    fclose(file);
    return true;
}

int run_python(const char *script, const char *input)
{
    pid_t pid = fork();

    if (pid < 0)
    {
        perror("fork");
        return -1;
    }

    if (pid == 0)
    {
        execlp("python3", "python3", script, input, (char *)NULL);
        perror("python3");
        _exit(127);
    }

    int status;
    while (waitpid(pid, &status, 0) < 0)
    {
        if (errno == EINTR)
            continue;
        perror("waitpid");
        return -1;
    }

    if (WIFEXITED(status))
        return WEXITSTATUS(status);

    if (WIFSIGNALED(status))
        return 128 + WTERMSIG(status);

    return -1;
}

bool is_exemple_file(const char *filename)
{
    if (strncmp(filename, "exemple", 7) != 0)
        return false;

    const char *p = filename + 7;

    if (!isdigit((unsigned char)*p))
        return false;

    while (isdigit((unsigned char)*p))
        p++;

    return strcmp(p, ".txt") == 0;
}

int compare_exemples(const void *a, const void *b)
{
    const char *file_a = *(const char **)a;
    const char *file_b = *(const char **)b;

    int num_a = atoi(file_a + 7);
    int num_b = atoi(file_b + 7);

    return (num_a > num_b) - (num_a < num_b);
}

int run_day(const struct options *opt)
{
    char dir_path[256];
    char script_path[256];
    char input_path[512];

    snprintf(dir_path, sizeof(dir_path), "%d/data/day%02d", opt->year,
             opt->day);

    snprintf(script_path, sizeof(script_path), "%d/src/day%02d.py", opt->year,
             opt->day);

    // Normal input
    if (!opt->exemple)
    {
        snprintf(input_path, sizeof(input_path), "%s/input.txt", dir_path);

        return run_python(script_path, input_path);
    }

    // Example inputs
    DIR *dir = opendir(dir_path);
    if (dir == NULL)
    {
        perror(dir_path);
        return -1;
    }

    char *files[256];
    size_t count = 0;

    struct dirent *entry;

    while ((entry = readdir(dir)) != NULL)
    {
        if (!is_exemple_file(entry->d_name))
            continue;

        if (count >= 256)
        {
            fprintf(stderr, "Too many example files\n");
            break;
        }

        files[count] = strdup(entry->d_name);
        if (files[count] == NULL)
            break;

        count++;
    }

    closedir(dir);

    qsort(files, count, sizeof(char *), compare_exemples);

    int result = 0;

    for (size_t i = 0; i < count; i++)
    {
        snprintf(input_path, sizeof(input_path), "%s/%s", dir_path, files[i]);

        printf("Running %s...\n", files[i]);

        int status = run_python(script_path, input_path);

        printf("\n");

        if (status != 0)
            result = status;

        free(files[i]);
    }

    if (count == 0)
    {
        fprintf(stderr, "No example files found in %s\n", dir_path);
        return -1;
    }

    return result;
}

int main(int argc, char *argv[])
{
    struct options *opt = options_parse(argc, argv);
    if (opt == NULL)
        return 1;

    if (!options_validate(opt))
    {
        free(opt);
        return 2;
    }

    if (!input_validate(opt))
    {
        free(opt);
        return 2;
    }

    int result = run_day(opt);

    free(opt);

    return result;
}
