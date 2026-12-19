\# Student Grades Manager



> A Python command-line application to manage students and their grades, with automatic average calculation and saved data.



\## 📌 About the Project



This project helps teachers or students keep track of grades. The user can add students, enter their grades, and the program calculates the average and gives an appreciation. Data is saved in a JSON file, so nothing is lost when the program closes.



This project was developed as part of \[Course Name] at \[University Name], under the supervision of Professor \[Professor Name].



\## ✨ Features



\- Add students with grades in several subjects

\- Automatic average and appreciation (Excellent, Very good, Good, Pass, Fail)

\- Display all students in a table

\- Search for a student by name

\- Delete a student

\- Show the best student

\- Data saved automatically in a JSON file

\- No external libraries required



\## 🛠️ Technologies Used



\- Python 3

\- JSON for data storage

\- Git \& GitHub for version control and teamwork



\## 📁 Project Structure



```

grades-manager/

├── main.py            # main menu and program loop

├── student.py         # student operations (add, search, delete...)

├── storage.py         # load and save data (JSON)

├── utils.py           # helper functions (input validation, appreciation)

├── data/

│   └── students.json  # saved data

├── .gitignore

└── README.md

```



\## ⚙️ Installation



1\. Make sure Python 3 is installed:

&#x20;  ```bash

&#x20;  python --version

&#x20;  ```

2\. Clone the repository:

&#x20;  ```bash

&#x20;  git clone https://github.com/USERNAME/REPO\_NAME.git

&#x20;  ```

3\. Go into the project folder:

&#x20;  ```bash

&#x20;  cd REPO\_NAME

&#x20;  ```



\## ▶️ Usage



```bash

python main.py

```



\*\*Example:\*\*



```

=== Student Grades Manager ===

1\) Add a student

...

Choose an option: 1

Student name: Sara

Grade in Math (0-20): 15

Grade in Physics (0-20): 13

Grade in English (0-20): 17

Student 'Sara' added. Average: 15.00

```



\## 🔍 Appreciation Scale



| Average | Appreciation |

|---|---|

| 16 and above | Excellent |

| 14 to 15.99 | Very good |

| 12 to 13.99 | Good |

| 10 to 11.99 | Pass |

| Below 10 | Fail |



\## 🚀 Future Improvements



\- Edit a student's grades

\- Export results to a CSV file

\- Add a graphical interface (Tkinter)

\- Add coefficients for each subject

\## 👥 Team Members



| Name | GitHub |

|---|---|

| \[Hemmal Khedidja] | \[tara5858](https://github.com/tara5858) |

| \[Aboud Ndjla] | \[nadjlaabo2006-art](https://github.com/nadjlaabo2006-art) |

&#x20; \[Bennai Maroua] | \[marouabennai941-cmd](https://github.com/marouabennai941-cmd) |









