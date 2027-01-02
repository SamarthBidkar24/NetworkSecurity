import sys
try:
    from networksecurity.logging import logger
except ModuleNotFoundError as exc:
    if exc.name != "networksecurity":
        raise
    import os
    sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    from networksecurity.logging import logger

class NetworkSecurityException(Exception):
    def __init__(self, error_message, error_details=sys):
        super().__init__(str(error_message))
        self.error_message = error_message

        if hasattr(error_details, "exc_info"):
            _, _, exc_tb = error_details.exc_info()
        else:
            _, _, exc_tb = error_details

        if exc_tb is not None:
            while exc_tb.tb_next is not None:
                exc_tb = exc_tb.tb_next
            self.lineno = exc_tb.tb_lineno
            self.file_name = exc_tb.tb_frame.f_code.co_filename
        else:
            self.lineno = "unknown"
            self.file_name = "unknown"

    def __str__(self):
        return "Error occurred in script: [{}] at line number: [{}] error message: [{}]".format(
            self.file_name,
            self.lineno,
            str(self.error_message),
        )

if __name__ == "__main__":
    try:
        logger.logging.info("Enter the try block")
        a = 1/0
        print("This will not be printed due to the exception.")
    except Exception as e:
        raise NetworkSecurityException(e,sys)