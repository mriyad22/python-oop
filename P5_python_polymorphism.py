"""
2nd key concept of oop
    The word "polymorphism" means "many forms", and in programming
    it refers to methods/functions/operators with the same name that can be executed on many objects or classes.

1. Function Polymorphism
    The len() function can be used on different types of objects, such as strings, lists, and tuples.

    1.1 String:
        For strings len() returns the number of characters.

    1.2 Tuple:
        For tuples len() returns the number of items in the tuple.

    1.3 List:
        For lists len() returns the number of items in the list.

    1.4 Dictionary:
        For dictionaries len() returns the number of key/value pairs in the dictionary.



2. Class polymorphism
    - polymorphism is often used in Class methods, where we can have multiple classes with the same method name.

    - For example, say we have three classes: Car, Boat, and Plane, and they all have a method called move():
"""
from fileinput import filename
from sys import dont_write_bytecode
from turtledemo import chaos

# class Car:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#
#     def move(self):
#         print('Drive')
#
# class Boat:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#
#     def move(self):
#         print('Sail')
#
# class Plane:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#
#     def move(self):
#         print('Fly')
#
# car1 = Car('BMW', 'X5')
# boat1 = Boat('Ibiza', 'Touting 20')
# plane1 = Plane('Boeing', 747)
#
# for  a in (car1, boat1, plane1):    #--> Look at the for loop at the end. Because of polymorphism we can execute the same method for all three classes.
#     a.move()





"""
3. Inheritance Class Polymorphism
    What about classes with child classes with the same name? Can we use polymorphism there?
    
    Yes. If we use the example above and make a parent class called Vehicle, and make Car, Boat, Plane child classes of Vehicle, 
    the child classes inherits the Vehicle methods, but can override them.
"""

# class Vehicle:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#
#     def move(self):
#         print("Move!")
#
#
# class Car(Vehicle):
#     pass
#
#
# class Boat(Vehicle):
#     def move(self):
#         print('sail!')
#
#
# class Plane(Vehicle):
#     def move(self):
#         print('Fly!')
#
#
# car1 = Car('Ford', 'Mustang')
# boat1 = Boat('Ibiza', 'Touting 20')
# plane1 = Plane('Boeing', '747')
#
# for a in (car1, boat1, plane1):
#     print(a.brand, a.model)
#     a.move()

"""
Child classes inherits the properties and methods from the parent class.

In the example above you can see that the Car class is empty, but it inherits brand, model, and move() from Vehicle.

The Boat and Plane classes also inherit brand, model, and move() from Vehicle, but they both override the move() method.

Because of polymorphism we can execute the same method for all classes.
"""


#-----------------------------------------------------------------------------------------------------------------------




"""
4. Method Overriding (Polymorphism through classes)
    Suppose you have two classes, Dog and Cat, both of which have a speak() method, but they produce different sounds.
"""

# class Dog:
#     def speak(self):
#         return "Dog says ঘেউ ঘেউ!"
#
# class Cat:
#     def speak(self):
#         return "Cat says মিউ মিউ!"
#
# annimals = [Dog(), Cat()]
#
# for annimal in annimals:
#     print(annimal.speak())







"""
5. Duck Typing (The most common form in Python)
    There is a famous saying in Python: "If it walks like a duck and quacks like a duck, then it must be a duck."
    
    In other words, rather than looking at an object's actual class or inheritance, Python simply checks 
    if it possesses the required methods or attributes; if it does, Python can use it.
"""

# class Bird:
#     def move(self):
#         return "Flying with wings spread"
#
#
# class Fish:
#     def move(self):
#         return "It is swimming by moving its fins."
#
#
# def start_moving(creature):
#     print(creature.move())
#
# start_moving(Bird())
# start_moving(Fish())







"""
PROJECT***
6. Python polymorphism with payment gateway (Bkash, Nagad, Card).
    Suppose you have an e-commerce or food delivery app. Users can make payments using bKash, Nagad, or a card. 
    By using polymorphism, your checkout logic doesn't need to know which specific gateway is being used; 
    you can simply call the 'pay(amount)' method for any gateway, and it will work.
"""

# class BkashPayment:
#     def __init__(self, phone_number):
#         self.phone_number = phone_number
#
#     def pay(self, amount):
#         return f"Successful payment of {amount} from bKash: ({self.phone_number})."
#
# class NagadPayment:
#     def __init__(self, pnone_number):
#         self.pnone_number = pnone_number
#
#     def pay(self, amount):
#         return f"Successful payment of {amount} Nagad: ({self.pnone_number})."
#
# class CardPayment:
#     def __init__(self, card_last4, bank_name):
#         self.card_last4 = card_last4
#         self.bank_name = bank_name
#
#     def pay(self, amount):
#         return f'{amount} paid with {self.bank_name} Card: (**** {self.card_last4}).'
#
#
#
# def process_checkout(payment_method, total_amount):
#     print("Payment is processing.....")
#     receipt = payment_method.pay(total_amount)
#     print(receipt)
#
# process_checkout(BkashPayment('01234-567890'), 1200 )
# process_checkout(NagadPayment('01234-567891'), 1800 )
# process_checkout(CardPayment(2314, 'islami_bank'), 3000)








"""
PROJECT***
7. Notification Sender System (Email, SMS, Push Notifications)

    Create a system to send notifications to users in an app.
    
        Classes: EmailNotification, SmsNotification, PushNotification
        Common method: send(message)
        Challenge:
            1. EmailNotification will contain recipient_email and subject.
            2. SmsNotification will contain phone_number.
            3. PushNotification will contain device_token.
            4. Write a notify_users(notifiers, message) function, which will send messages to all the mediums in the list.
"""
# class EmailNotification:
#     def __init__(self, recipient_email, subject):
#         self.recipient_email = recipient_email
#         self.subject = subject
#
#     def send(self, message):
#         return f"Sender: {self.recipient_email} | Subject: {self.subject} | message: {message}"
#
# class SmsNotification:
#     def __init__(self, phone_number):
#         self.phone_number = phone_number
#
#     def send(self, message):
#         return f"Sms number: {self.phone_number} | Message: {message}"
#
# class PushNotification:
#     def __init__(self, device_token):
#         self.device_token = device_token
#
#     def send(self, message):
#         return f"Push device: {self.device_token} | Message: {message}"
#
#
# def notify_users(notifiers, message):
#     for notifier in notifiers:
#         result = notifier.send(message)
#         print(result)
#
# channels = [
#     EmailNotification('shadwo@gmail.com', 'order confirmation'),
#     SmsNotification('011999999995'),
#     PushNotification('fcm_device_token_89832')
# ]
#
# notify_users(channels, 'Your order has been successfully packed.')






"""
PROJECT***
8. Media Player Controller (Audio, Video, Podcast)

    Implement the logic for playing different types of files in a media player.
        Classes: AudioTrack, VideoClip, PodcastEpisode
        Common methods: play() and get_duration()
        Challenge:
            1. Each class should have its own specific attributes (e.g., bitrate, resolution, episode_number).
            2. Create a Playlist class with a play_all() method that calls the play() method for each item and calculates the total duration.
"""

# class AudioTrack:
#     def __init__(self, title, duration_seconds, bitrate):
#         self.title = title
#         self.duration_seconds = duration_seconds
#         self.bitrate = bitrate
#
#     def play(self):
#         return f'[Audio] {self.title} is playing {self.bitrate} kbps'
#
#     def get_duration(self):
#         return self.duration_seconds
#
# class VideoClip:
#     def __init__(self, title, duration_seconds, resolution):
#         self.title = title
#         self.duration_seconds = duration_seconds
#         self.resolution = resolution
#
#     def play(self):
#         return f'[Video] {self.title} is playing {self.resolution}'
#
#     def get_duration(self):
#         return self.duration_seconds
#
#
# class PodcastEpisode:
#     def __init__(self, title, duration_seconds, episode_number):
#         self.title = title
#         self.duration_seconds = duration_seconds
#         self.episode_number = episode_number
#
#     def play(self):
#         return f"[Podcast Ep #{self.episode_number}] '{self.title}' is playing"
#
#     def get_duration(self):
#         return self.duration_seconds
#
#
#
# class Playlist:
#     def __init__(self, name):
#         self.name = name
#         self.items = []
#
#     def add_item(self, media_item):
#         self.items.append(media_item)
#
#     def play_all(self):
#         print(f"====== Playlist: {self.name} ======")
#         total_seconds = 0
#
#         for item in self.items:
#             print(item.play())
#             total_seconds += item.get_duration()
#
#         minutes = total_seconds // 60
#         seconds = total_seconds % 60
#         print(f"Total time: {minutes} minutes {seconds} seconds | total seconds: ({total_seconds} seconds)")
#
# my_playlist = Playlist("Morning Focus List")
# my_playlist.add_item(AudioTrack('Lo-Fi Chill Beat', 215, 320))
# my_playlist.add_item(VideoClip('Python OOP Tutorial', 640, '1080p'))
# my_playlist.add_item(PodcastEpisode('Learn python', 1290, 10))
#
# my_playlist.play_all()







"""
PROJECT***
9. Document Exporter (PDF, CSV, JSON)
    Create a tool to export the same data into different formats.

        Classes: PdfExporter, CsvExporter, JsonExporter
        Common Method: export(data, filename)
        Challenge:
            1. Each class should take data (in the form of a dictionary or list) and generate an output format (or string) specific to its own style.
            2. Create a function named 'download_report(exporter, data, filename)' that can accept any exporter object.

        Practice Tip:
            Focus on calling the common method directly, rather than checking the object type (e.g., using 'isinstance').
            Try adding at least one new class to each project later on, and verify that it works without requiring any changes to the core functions or loops.
"""

import csv
import io
import json

class PdfExporter:
    def export(self, data, filename):
        lines = [f"=== PDF REPORT: {filename} ==="]
        for row in data:
            formatted_row = " | ".join(f"{k}: {v}" for k, v in row.items())
            lines.append(formatted_row)
        lines.append("=== END OF PDF REPORT ===")
        return '\n'.join(lines)


class CsvExporter:
    def export(self, data, filename):
        if not data:
            return f"File: {filename} (Empty CSV)"

        output = io.StringIO()  #--> io.StringIO() creates a virtual text file in the computer's memory (RAM).

        """
        csv.DictWriter can convert dictionary data into CSV rows.
        output: where the data will be written (to that virtual file of ours)
        fieldnames=data[0].keys(): All keys are extracted from the first dictionary in the 'data' list ('data[0]') and set as the column headers for the CSV.
        """
        writer = csv.DictWriter(output, fieldnames=data[0].keys())
        writer.writeheader()    #--> writer.writeheader(): Writes the column names (eg: Name,Role) in the first line of the CSV according to the set fieldnames.
        writer.writerows(data)   #--> writer.writerows(data): It takes the values from each dictionary in the list, separates them with commas (,), and writes them onto successive lines.
        return f"--- CSV File: {filename} ---\n{output.getvalue().strip()}"     #--> output.getvalue(): Retrieves everything that has been written into the virtual file as a single string.


class JsonExporter:
    def export(self, data, filename):
        json_content = json.dumps(data, ensure_ascii=False, indent=4)
        return f"--- JSON File: {filename} ---\n{json_content}"


def download_report(exporter, data, filename):
    print(f"Report is being created ({filename})")
    exported_output = exporter.export(data, filename)
    print(exported_output)
    print('-' * 40)


#demo data
sales_data = [
    {"item": "keyboard", "qty":2, "price":1800},
    {"item": "Mouse", "qty": 3, "price": 750}
]

download_report(PdfExporter(), sales_data, "sales_report.pdf")
download_report(CsvExporter(), sales_data, "sales_report.csv")
download_report(JsonExporter(), sales_data, "sales_report.json")