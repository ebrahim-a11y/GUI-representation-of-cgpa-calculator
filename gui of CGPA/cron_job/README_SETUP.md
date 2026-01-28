# How to Schedule the GPA Processor (Windows "Cron")

Since you are on Windows, the equivalent of a "Cron" job is the **Task Scheduler**.

## Option 1: Using Command Line (Fastest)

Open Command Prompt as Administrator and run the following command to schedule the script to run daily at 9:00 AM:

```cmd
schtasks /create /tn "GPA_Calculator_Job" /tr "python \"c:\Users\Ibrahim\Desktop\gpa gul\cron_job\gpa_processor.py\"" /sc daily /st 09:00
```

## Option 2: Using Task Scheduler GUI

1. Press `Win + R`, type `taskschd.msc` and press Enter.
2. Click **Create Basic Task** in the right sidebar.
3. Name it "GPA Calculator Job".
4. Choose **Daily** -> **Next**.
5. Set the time -> **Next**.
6. Choose **Start a program** -> **Next**.
7. In "Program/script", browse to your Python executable (e.g., `python.exe`).
   - If you don't know where it is, run `where python` in cmd.
8. In "Add arguments", type:
   `"c:\Users\Ibrahim\Desktop\gpa gul\cron_job\gpa_processor.py"`
9. In "Start in", type:
   `"c:\Users\Ibrahim\Desktop\gpa gul\cron_job\"`
10. Click **Finish**.

## Testing
You can run the script manually to see if it works:
```cmd
python "c:\Users\Ibrahim\Desktop\gpa gul\cron_job\gpa_processor.py"
```

Check `gpa_history.log` in the same folder to see the results.
