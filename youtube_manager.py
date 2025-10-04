import json


def list_all_videos(videos):
   print('\n')
   print("*"*60 ,"\n\n")
   for index,video in enumerate(videos, start=1) :
       print(f'{index}. Name: {video['name']} Time: {video['time']} ')
   print("\n\n","*"*60)

def add_video(videos):
    name=input("Enter the video name:")
    time=input("Enter the video time:")
    videos.append({'name': name, 'time': time})
    save_data_helper(videos)

def remove_video(videos):
    list_all_videos(videos)
    index=int(input("Enter the video index to remove:"))
    if 1 <= index <= len(videos):
        videos.pop(index-1)
        save_data_helper(videos)
    else:
        print('Invalid index')


def update_video(videos):
    list_all_videos(videos)
    index=int(input("Enter the video index to update:"))
    if 1<= index <= len(videos):
        name=input("Enter the updated video name:")
        time=input("Enter the updated video time:")
        videos[index-1] = {'name': name, 'time': time}
        save_data_helper(videos)
    else:
        print('Invalid index')


def load_data():
    try:
        with open('youtbue.txt', 'r') as file:
            test= json.load(file)
            # print(test)
            return test
            
    except FileNotFoundError:
        return []

def save_data_helper(videos):
    with open('youtbue.txt', 'w') as file:
        json.dump(videos, file)



def main() :
    videos=load_data()
    while True:
        print('Youtube Manager :')
        command = input('1. List all youtube videos\n2. Add a new youtube video\n3. Remove a yotube video\n4. Update a video\n5. Exit\nChoose an option: ')
        # print(videos)
        match command:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                remove_video(videos)
            case '4':
                update_video(videos)
            case '5':
                print('Exiting...')
                break
            case _:
                print('Invalid option. Please try again.')

if __name__ == '__main__':
    main()
            