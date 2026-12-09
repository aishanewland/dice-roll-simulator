# Dice Roll Simulator

## What it does
This is a program that simulates rolling two dice, adding the sum  of both dice, plotting the result on the bar chart to visualize how often each sum shows up.


## Installation

Create and activate a virtual environment, then install the dependencies for your operating system.

### macOS


python3 -m venv .venv
source .venv/bin/activate
python -m pip install colour matplotlib


### windows

py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install colour matplotlib

### ubuntu

sudo apt install python3-venv
python3 -m venv .venv
source .venv/bin/activate
python -m pip install colour matplotlib



In VS Code, select the project's .venv interpreter before running the program.
Enter desired color.
Enter the number of rolls when it asks you.
A bar chart will pop up showing the results.



![Simulation of 100,000 rolls.](100000RollsSimulation.png)