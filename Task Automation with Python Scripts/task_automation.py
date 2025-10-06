import os
import re
import shutil
import requests


class Task_Automation:
    def __init__(self):
        self.source = r"C:\Users\sarfaraj\Desktop\CodeAlpha Intern\Tasks\Task Automation with Python Scripts\all_files"
        self.destination = r"C:\Users\sarfaraj\Desktop\CodeAlpha Intern\Tasks\Task Automation with Python Scripts\jpg_files"

    def moving_files(self):
        try:
            for file in os.listdir(self.source):
                if file.endswith(".jpg"):
                    src_path = os.path.join(self.source, file)
                    dest_path = os.path.join(self.destination, file)

                    shutil.move(src_path, dest_path)
                    print(f"Moved: {file}")

            print("All .jpg files successfully moved!")

        except FileNotFoundError:
            print("Error: Source or destination folder not found.")
        except PermissionError:
            print("Error: Permission denied while moving files.")
        except Exception as e:
            print(f"An unexpected error occurred while moving files: {e}")

    def extracting_emails(self):
        try:
            with open('notification.txt', 'r') as f:
                data = f.read()
                lst = re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', data)
                print("Emails extracted successfully")

            with open('emails.txt', 'w') as f:
                f.write("\n".join(lst))
                print("Emails saved successfully")

        except FileNotFoundError:
            print("Error: 'notification.txt' file not found.")
        except PermissionError:
            print("Error: Permission denied while reading/writing files.")
        except Exception as e:
            print(f"An unexpected error occurred while extracting emails: {e}")

    def scrape_webpage_title(self):
        url = "https://www.google.com"
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raises HTTPError for bad responses

            html_content = response.text
            title_match = re.search('<title>(.*?)</title>', html_content, re.IGNORECASE)

            if title_match:
                title = title_match.group(1)
                print("Webpage Title:", title)

                with open('title.txt', 'w') as f:
                    f.write(title)
            else:
                print("No title found on this webpage.")

        except requests.exceptions.RequestException as e:
            print(f"Error fetching webpage: {e}")
        except PermissionError:
            print("Error: Permission denied while writing 'title.txt'.")
        except Exception as e:
            print(f"An unexpected error occurred while scraping the webpage title: {e}")


def main():
    task = Task_Automation()
    task.moving_files()
    task.extracting_emails()
    task.scrape_webpage_title()


if __name__ == '__main__':
    main()
