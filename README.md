# Kelvin Helmholtz Instability Docker Example

---

This 2D simulation of a Kelvin Helmholtz instability is a basic example of how to use Docker to easily share experiments. It uses PLUTO to do the heavy lifting of running the simulation. An mp4 of the simulation is provided for reference of what the output should look like. 

---

## How to run 

### 0. Prerequisites
Make sure the following are installed:
* git
* Docker

### 1. git clone this repo

Run the following command to clone this repo onto your machine
```git clone git@github.com:JackyL100/Kelvin-Helmholtz-Instability-Docker-Example.git ```

### 2. Download PLUTO

This simulation is powered by PLUTO, so you will need to download it to run this example. I left it out of this repo due to reduce the size. Click the following link to download PLUTO: https://plutocode.ph.unito.it/download.html

### 3. Copy PLUTO into the folder containing this repo
Make a copy of PLUTO in the repo to isolate it from other projects on your system that may use PLUTO
``` 
cd <path to folder containing this repo>
mkdir pluto_package
cp -r <path to PLUTO> pluto_package
```

### 4. Edit Pluto Compiler Configuration
I encountered an issue with compiling PLUTO within the Docker container related to the configuration files provided in PLUTO. To fix this, navigate to pluto_package/Config/Linux.*.defs and on the line starting with CFLAGS, change the value of the -std flag to be gnu17. It should look like this after the edit:
```
CFLAGS   = -c -O3 -std=gnu17 -Wundef
 ```

### 5. Create Docker Image
Create a docker image that will serve as the blueprint as for creating the docker containers that will actually run the code
```
docker build -t <whatever name you want> 
```
The -t flag specifies the name of the image in the build command

### 6. Create and Run Docker Container
Now that you created a docker image, you can readily run a container that will run the simulation.
```
docker run -it <name of the docker image you created>
```
The -it command provides a terminal inside the container for you to build and run the simulation.

### 7. Run setup.py
Run PLUTO's setup script to create a makefile that will allow us to compile the simulation.
```
python3 pluto_package/setup.py
```
Select change makefile and then Linux.gcc.defs. Then, quit the script.

### 8. Compile the simulation
Compile the simulation using
```
make
```

### 9. Run the simulation
Run the simulation using
```
./pluto
```

Use the analysis tools as you please to analyze the simulation data that has been written to output.