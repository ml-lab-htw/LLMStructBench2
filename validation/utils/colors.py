class CliColors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    GREY = '\033[90m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

    @classmethod
    def error(cls, message):
        print(f"{cls.BOLD}[ERROR]{cls.ENDC}: {cls.FAIL}{message}{cls.ENDC}")

    @classmethod
    def dim(cls, message):
        """Muted grey line — for indented sub-steps / details."""
        print(f"{cls.GREY}{message}{cls.ENDC}")

    @classmethod
    def flag(cls, message):
        """Yellow line without the [WARNING] prefix — for inline status."""
        print(f"{cls.WARNING}{message}{cls.ENDC}")

    @classmethod
    def fail(cls, message):
        """Red line without the [ERROR] prefix — keeps indentation aligned."""
        print(f"{cls.FAIL}{message}{cls.ENDC}")

    @classmethod
    def success(cls, message):
        print(f"{cls.OKGREEN}{message}{cls.ENDC}")

    @classmethod
    def bold(cls, message):
        print(f"{cls.BOLD}{message}{cls.ENDC}")

    @classmethod
    def warning(cls, message):
        print(f"{cls.BOLD}[WARNING]{cls.ENDC}: {cls.WARNING}{message}{cls.ENDC}")

    @classmethod
    def info(cls, message):
        print(f"{cls.BOLD}[INFO]{cls.ENDC}: {cls.OKCYAN}{message}{cls.ENDC}")

    @classmethod
    def headline(cls, message):
        print(f"\n\n{cls.HEADER}{cls.BOLD}{message}{cls.ENDC}")
        print("-"*32)
        pass



