import datetime

def update_activity_file():
    with open('last_update.txt', 'w') as f:
        f.write(f'Last automated update: {datetime.datetime.now()}\n')

if __name__ == '__main__':
    update_activity_file()

