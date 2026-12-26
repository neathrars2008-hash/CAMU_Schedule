# Ex08 CAMU Schedule using Bootstrap
## Date:26.12.2026

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the ```<head>``` section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :
```
<html>
    <head>
        <title>SLOTS</title>
        <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.1/css/bootstrap.min.css">
        <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.7.1/jquery.min.js"></script>
        <script src="https://maxcdn.bootstrapcdn.com/bootstrap/3.4.1/js/bootstrap.min.js"></script>
    </head>
    <body >
        
        <h1>TIME TABLE SLOT - NEATHRA R S (26018653)</h1>
        <table class="table" align="center" >
            <tr class="bg-primary">
                <th>Day/Time</th>
                <td>Monday</td>
                <td>Tuesday</td>
                <td>Wednesday</td>
                <td>Thursday</td>
                <td>Friday</td>
                <td>Saturday</td>
            </tr>
            <tr class="bg-light">
                <th >08.00-09.30</th>
                <td>MAT</td>
                <td>CL</td>
                <td>MAT</td>
                <td>PYTHON</td>
                <td>PYTHON</td>
                <td rowspan="5">FREE SLOT</td>
            </tr>
            <tr class="bg-primary">
                <th ">09.45-11.15</th>
                <td>PYTHON</td>
                <td>FWAD</td>
                <td>FREE SLOT</td>
                <td>CL</td>
                <td>FWAD</td>
            </tr>
            <tr  cellpadding="15" class="bg-light">
                <th >11.15-1.15</th>
                <TD colspan="5" align="center">LUNCH</TD>
                
               
            </tr>
            <tr class="bg-primary">
                <th >01.15-02.45</th>
                <td>FWAD</td>
                <td>BEE</td>
                <td>FREE SLOT</td>
                <td>C.E</td>
                <td>FREE SLOT</td>
                
               
            </tr>
            <tr class="bg-light">
                <th >03.00-04.30</th>
                <td>EDM</td>
                <td>C.E</td>
                <td>CDS</td>
                <td>FREE SLOT</td>
                <td>EDM</td>
                
              
            </tr>
        </table>

        <br>

        
        <table class="table" align="center" >
            <tr class="bg-dark">
                <td>S.No</td>
                <td>Subject Code</td>
                <td>Subject Name</td>
            </tr>
            <tr class="bg-warning">
                <td>1.</td>
                <td>19AI414</td>
                <td>Fundamentals Of Web Application Development</td>
            </tr>
             <tr class="bg-dark">
                <td>2.</td>
                <td>19MA201</td>
                <td>Calculus And Matrix Algebra</td>
            </tr>
            <tr class="bg-warning" >
                <td>3.</td>
                <td>19CS418</td>
                <td>Cyber Law</td>
            </tr>
             <tr class="bg-dark">
                <td>4.</td>
                <td>19AI301</td>
                <td>Python Programming</td>
            </tr>
             <tr class="bg-warning" >
                <td>5.</td>
                <td>19EE305</td>
                <td>Basic Electrical, Electronic and Measurement Engineering</td>
            </tr>
             <tr class="bg-dark">
                <td>6.</td>
                <td>19AI302</td>
                <td>Engineering Design and Modelling</td>
            </tr>
             <tr class="bg-warning">
                <td>7.</td>
                <td>5R1-1</td>
                <td>Communicative English</td>
            </tr>
             <tr class="bg-dark">
                <td>8.</td>
                <td>4U5-1</td>
                <td>Career Development Skills</td>
            </tr>
        </table>
    </body>
</html>
```

## OUTPUT:
![alt text](image.png)

## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
