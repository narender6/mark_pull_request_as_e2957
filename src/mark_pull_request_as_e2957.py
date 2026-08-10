import sys

def run(*args):
    return 'Hello from Mark Pull Request As Depending On (built from demand: https://github.com/isaacs/github/issues/959)'

def cli(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    print(run(*argv)); return 0

if __name__ == '__main__':
    sys.exit(cli())
