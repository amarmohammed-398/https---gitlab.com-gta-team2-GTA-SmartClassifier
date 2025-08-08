**Amar's Notes:**
```bash
VE: venv\Scripts\activate
```
```bash
.exe: pyinstaller --onefile --additional-hooks-dir=hooks --add-data "streamlit_app.py;." run.py       (run in VE)
```
```bash
Dev mode run: streamlit run streamlit_app.py                                            (run in VE)
```
```bash
Package update:  pip freeze > requirents.txt
```