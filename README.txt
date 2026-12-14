MIRRORGUARD — Local CPU Sim integration

1. Extract this ZIP. Use Python 3.8+ and your existing CPU Sim 4.x installation with compatible Java 8/JavaFX. No pip packages required.
2. Double-click setup.bat (or run python setup.py in VS Code). Paste the folder path containing CPU Sim JAR files and press Enter for Java on PATH. Setup runs two real CPU Sim tests. Alternatively, edit config.json in Notepad. Set cpusim_folder to the extracted folder containing the CPU Sim JARs (use forward slashes). java_exe can be "java" if Java 8 is on PATH, otherwise the full path to java.exe, using forward slashes. Example: C:/Program Files/Java/jre1.8.0_503/bin/java.exe (verify the actual folder name first).
3. In VS Code terminal (inside MirrorGuard), run: py -3 server.py --test 12344321
   Expected JSON result 0. Then: py -3 server.py --test 12349321
   Expected JSON result 1. If py is unavailable, use python instead.
4. Run py -3 server.py (or double-click start.bat). Open http://127.0.0.1:8000 in your browser.
5. Enter 1234, Generate & send, Execute CPU Sim. Then Simulate single-character error and Execute again.

The server calls cpusim.Main -c -m <machine> -t <assembly>, sends the received string plus # and newline through stdin and parses the CPU's explicit numeric output from stdout. CPU Sim command-line mode is supported in the upstream source. Each request starts a fresh JVM with initialized registers. No reverse-string comparison is used to determine the result in Python or JS. Sender reverses its payload only to construct the frame. There is no automatic fallback or fake success. Process time includes Java startup, NOT processor clock cycles or CPI.

processor/Palindrome16_Interactive.cpu: your existing machine, SYS opcode with console I/O.
processor/Web_Checker.a: same two-stack algorithm, numeric output and newline for backend; PTR_F at 98 and RESULT at 102. 63 characters maximum, # reserved.
processor/Console_Checker.a: existing interactive program for manual CPU Sim demonstration.
processor/Palindrome_Hardware.circ: independent hardware verification, not called by web server.

Native CPU Sim is not installed in the file creation environment; native end-to-end testing must be performed on your laptop. Server reports configuration and execution errors. Run python test_reference.py for the included 12-case assembly reference check, XML parsing and output parser check. These do not test the native Java engine. Use CPU Sim debug mode for actual microstep/CPI measurements. Local demo only, not production security or a CRC replacement.

Frontend files: web/index.html, web/style.css, web/script.js. Backend and CPU bridge: server.py. Setup: setup.py, setup.bat, config.json. Start: start.bat.
The dashboard shows sent/received frame cells and native console output. Live register/stack traces are not implemented; use CPU Sim debug mode to observe those.
