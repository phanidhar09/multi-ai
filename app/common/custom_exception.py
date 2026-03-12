import os
import sys
import logging
from datetime import datetime

class CustomException(Exception):
    def __init__(self, message:str, error_details: Exception=None):
        self.error_message = self.get_detailed_error_message(message, error_details)
        super().__init__(self.error_message)
    
    @staticmethod
    def get_detailed_error_message(message: str, error_details: Exception) -> str:
        _, _, exc_tb = sys.exc_info()
        file_name = exc_tb.tb_frame.f_code.co_filename if exc_tb else "Unknown"
        line_number = exc_tb.tb_lineno if exc_tb else "Unknown"
        detailed_message = f"Error occurred in file: {file_name} at line: {line_number}"
        if error_details:
            return f"{message} | {detailed_message} | Error Details: {str(error_details)}"
        return f"{message} | {detailed_message}"

    def __str__(self):
        return self.error_message