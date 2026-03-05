import sys

path = 'backend/routes/questions.py'
with open(path, 'r', encoding='utf-8') as f:
    text = f.read()

target = "    except Exception as e:\n        return jsonify({'error': str(e)}), 500"
replacement = """    except Exception as e:
        if 'FOREIGN KEY constraint failed' in str(e):
            return jsonify({'error': 'Session expired or user not found. Please log out and register/login again.'}), 401
        return jsonify({'error': str(e)}), 500"""

# Also update careers.py
path_c = 'backend/routes/careers.py'
with open(path_c, 'r', encoding='utf-8') as f:
    text_c = f.read()
    
# careers.py has "    except Exception as e:\n        return jsonify({'error': str(e)}), 500" in select_career
new_text = text.replace(target, replacement)
with open(path, 'w', encoding='utf-8') as f:
    f.write(new_text)

new_text_c = text_c.replace(target, replacement)
with open(path_c, 'w', encoding='utf-8') as f:
    f.write(new_text_c)

print("Patch applied successfully")
