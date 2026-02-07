def get_adult_user_names(users): return sorted([u['name'] for u in users if u.get('age',0)>=18])
