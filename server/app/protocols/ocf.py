import requests
import logging

# ten plik trzeba wrzucić do server/app/protocols
# i ustawić odpowiedni SYSTEM_PROTOCOL w server/app/config.py

from models import FlagStatus, SubmitResult

logger = logging.getLogger(__name__)

TIMEOUT = 5

# zmienić nr drużyny 
# (USTAWIĆ NA PEWNO DOBRY BO INACZEJ BEDZIEMY SUBMITOWAĆ INNYM FLAGI!!!)
TEAM_NUM = '2'
URL = f'https://submit.{TEAM_NUM}.ocf26.cyberlegion.pl'

if TEAM_NUM == '':
    raise Exception('USTAW NR DRUZYNY!!!!!')

def submit_flags(flags, config):
    for item in flags:
        try:
            flag_data = {'flag': item.flag}
            r = requests.post(URL, data=flag_data, timeout=TIMEOUT)

            response_text = r.text.strip()

            if r.status_code == 200:
                found_status = FlagStatus.ACCEPTED
            elif r.status_code >= 400 and r.status_code < 500:
                found_status = FlagStatus.REJECTED
            else:
                found_status = FlagStatus.QUEUED

            yield SubmitResult(item.flag, found_status, response_text)

        except Exception as e:
            logger.warning('Submit error, flag queued: %s', e)
            yield SubmitResult(item.flag, FlagStatus.QUEUED, str(e))
