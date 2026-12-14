# .Txt to .nsi python converter



A converter .txt to .nsi ( custom file extension but just a txt file my scipt can read )



Execute script using : py Txt\_to\_nsi\_converter %arg1 %arg2 %arg3

%arg1 : where to create the new file

%arg2 : what file to convert ( must be .txt ) , can be null using \_\_

%arg3 : what file to decode ( must be .nsi ) , can be null



Use those line to start the sample script : 

py Txt\_to\_nsi\_converter testResult test.txt; 

py Txt\_to\_nsi\_converter testResult \_\_ test.nsi;

