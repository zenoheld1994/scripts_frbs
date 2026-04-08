import configparser
#How to make it without writing any hardcode?
#We need an object config 

class Config:
    pass

config = Config()
config_env = configparser.ConfigParser()
config_env.read('config.env')

obj_list = config_env.get('OBJ_NAMES','OBJ_LIST').split(",")
for item in obj_list:
    item = item.strip()
    section, key = item.split(".")
    value = config_env.get(section,key,fallback=None)
    if value is None:
        continue

    setattr(config,key,value)



def init_config():
    config = configparser.ConfigParser()
    config.read('config.env')
    return config




