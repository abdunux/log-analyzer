import re

def parse_line(line):
    result = {}

    #extraier la date : les trois premier mots
    date_match = re.match(r'(\w+ \d+ \d+:\d+:\d+)', line)
    if date_match:
        result['date'] = date_match.group(1)

    #Extraire IP
    ip_match = re.search(r'from (\d+\.\d+\.\d+\.\d+)', line)
    if ip_match:
        result['ip'] = ip_match.group(1)

    #extract user
    user_match = re.search(r'for (\w+) from', line)
    if user_match:
        result['user']= user_match.group(1)

    #detecter type of event
    if 'Failed password' in line:
        result['event'] = 'FAILED_LOGIN'
        result['severity'] = 'MEDIUM'
    elif 'Accepted_password' in line:
        result['event'] = 'SUCCESS_LOGIN'
        result['severity'] = 'HIGH'
    elif 'Invalid user' in line:
        result['event'] = 'INVALID_USER'
        result['severity'] = 'MEDIUM'
    elif 'UFW BLOCK' in line:
        result['event'] = 'FIREWALL_BLOCK'
        result['severity'] = 'LOW'
    else:
        result['event'] = 'OTHER'
        result['severity'] = 'INFO'

    return result



def parse_file(filepath):
    logs = []
    with open(filepath, 'r') as f:
        for line in f:
            line = line.strip()
            if line:  # ignorer les lignes vides
                parsed = parse_line(line)
                parsed['raw'] = line  # garder la ligne originale
                logs.append(parsed)
    return logs

# TEST
if __name__ == '__main__':
    logs = parse_file('data/sample.log')
    for log in logs:
        print(log)
        print('---')

