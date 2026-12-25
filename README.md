# Smart House Management Software 🏠

A simple **Smart House Management System** developed in Python as a university software project.

The project demonstrates **Object-Oriented Programming, SOLID principles, and layered architecture** using a CustomTkinter GUI.

## ✨ Features

- 🏠 Dashboard for managing the smart house
- 🚪 Add and remove rooms
- 💡 Control lights (ON/OFF)
- 🚪 Control doors (OPEN/CLOSED)
- 🌡️ Monitor temperature
- ❄️ Control fridge and its temperature
- 👤 Add and remove users
- ⚙️ Basic application settings
- 🎨 Custom icons and dark/light appearance

## 🛠️ Technologies

- Python
- CustomTkinter
- Pillow
- Object-Oriented Programming
- SOLID Principles

## 📁 Project Structure

```text
Smart-House-Management/
│
├── application/       # Application services
├── domain/            # Core classes and devices
├── presentation/      # GUI and UI components
├── assets/            # Images and icons
│
├── main.py
└── README.md
```

## 🏗️ Architecture

The project uses a simple layered structure:

```text
Presentation
     ↓
Application Services
     ↓
Domain
```

The GUI is separated from the application logic and domain classes to make the project easier to understand and maintain.

## 🔄 Refactoring

The original project had a large `dashboard.py` file with approximately **1412 lines**.

After refactoring, the dashboard was reduced to around **440 lines** by separating different responsibilities into classes such as:

- `DeviceCard`
- `RoomCard`
- `UsersView`
- `SettingsView`
- `Dialogs`
- `IconManager`
- `DeviceStatus`

This made the code much cleaner and easier to manage.

## 🐳 Docker

The project is Dockerized using Python 3.12 and can be successfully built and executed inside a Docker container.

The Docker image includes the required Python packages, CustomTkinter, Pillow, and Tkinter.

### GUI Limitation

The application uses CustomTkinter for its graphical interface. When running inside a Linux Docker container, the GUI cannot be displayed directly because the container does not have access to a display server.

The application therefore successfully runs its core logic and services inside the container, but displaying the desktop GUI requires additional display configuration.

This limitation is related to the graphical environment of the container, not the application itself.

## 🚀 How to Run

### Install dependencies

```bash
pip install customtkinter pillow
```

### Run the application

```bash
python main.py
```

University Software Project