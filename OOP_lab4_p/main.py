# coding: cp1251

from Park import Park
from UI import UI
from Logging import configure_logging, log_exception
from MyBaseException import MyBaseException
import sys

def main() -> None:
    try:
        configure_logging()
        my_park = Park()

        #запуск інтерфейсу
        UI.run(park = my_park)
    except MyBaseException as exception:
        log_exception(exception)
        print ("A critical error.")
    except Exception as exception:
        print("Unknown exception.", file = sys.stderr)

if __name__ == "__main__":
    main()