import telebot
from telebot.types import ReplyKeyboardMarkup,ReplyKeyboardRemove,InlineKeyboardMarkup,InlineKeyboardButton,KeyboardButton
from telebot.util import antiflood
import os
from dml import *
from dql import *
from lang import *
import time
import datetime
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    handlers=[logging.FileHandler('bot.log', encoding='utf-8'), logging.StreamHandler()])
log = logging.getLogger('bot')

API_TOKEN = os.environ.get('bot_TOKEN')
des_channel_cid=os.environ.get('Channel')
bot = telebot.TeleBot(API_TOKEN)
hideboard=ReplyKeyboardRemove()

admin_steps=dict()
admin=[9261573613]
main_admin=[9261573613]
shopping_card=dict()
sub_shopping_card=dict()


commands={'start'   : language['start']
    ,'help'  :   language['help']
    ,'support':   language['support'] }

admin_command={'add_class' :  language['add_class'],
              'add_trainer' :  language['add_trainer'],
               'add_sub' :  language['add_sub'],
                'add_admin' :  language['add_admin']
                ,'remove_admin':  language['remove_admin'],
                'remove_sub': language['remove_sub'],}


message_id = {
    'start' : 2
    ,'pic'  : 3
    ,'classes': 6,
    'subs' :11,
    'trainers_list':12,
     'phone_num' : 16,
     'support': 17,
    'class_name' : 18
        ,'class_t' :19  ,
          'class_p':20,
          'class_c':21,
        'class_t_id': 22,
        'add_c' : 23,
        'cid_new':24,
        'admin_added' :25,
        'admin_removed':26,
        'dont_und':27,
        'sub_db':28,
        'admin_start':29
        ,'sub_name':30,
        'sub_s':31
        ,'sub_e':32,
        'sub_db': 33,
        'button_class':34,
        'button_sub':35,
        'button_tlist':36
        ,'button_account':37,
        'recid':38,
        'r_name':39,
        'r_addres':40,
        'r_phone':41,
        'sub_p':42,
        't_name':43,
        't_field':44
        ,'t_addres':45
        ,'t_phone':46,
        't_add':47,
        's_i':48,
        's_delete':49
        }

class_steps=dict()
class_data=dict()

sub_steps=dict()
sub_data=dict()

t_steps=dict()
t_data=dict()

user_steps=dict()
user_data=dict()
remove_steps = {}

#functions

def send_message(*args,**kwargs):
    try:
        return antiflood(bot.send_message, *args, **kwargs)
    except Exception:
        log.exception('ERROR: could not send a message')

def listener(messages):
    """
    When new messages arrive TeleBot will call this function.
    """
    for m in messages:
        pass

bot.set_update_listener(listener)  

def class_markup(class_name):
    markup = InlineKeyboardMarkup()
    data=class_datas()
    for id,items in data.items():
        if items[0].strip()==class_name.strip():
            markup.add(
            InlineKeyboardButton(str(id), callback_data=f'class: {str(id)}'))
    return markup

def sub_markup(subs_name):
    markup = InlineKeyboardMarkup()
    data=sub_datas()
    for id,items in data.items():
        if items[0].strip()==subs_name.strip():
            markup.add(
            InlineKeyboardButton(str(id), callback_data=f'sub: {str(id)}'))
    return markup

def end_markup():
    markup = InlineKeyboardMarkup()
    markup.add(
               InlineKeyboardButton(language['register'], callback_data=language['register']),
               InlineKeyboardButton(language['cancel'], callback_data=language['cancel']) )
    return markup

def classes(name):
    class_information=class_datas()
    text=language['class_info'].format(name)+'\n'
    text+='-------------------------------------------- \n'
    for key,information in class_information.items():
        if information[0]==name:
            text += f"{key}: {language['name']}: {information[0]}, {language['time']}: {information[1]}, {language['price']}: {information[2]}, {language['t_id']}: {information[4]}\n"
    return text

def class_detail(key):
    class_information=class_datas()
    value = class_information[int(key)]
    text = f"{key}: {language['name']}: {value[0]}, {language['time']}: {value[1]}, {language['price']}: {value[2]}, {language['t_id']}: {value[4]}\n"
    return text

def class_members():
    class_information = class_datas()
    member_information = all_each_class_data()
    text = ''
    for key, information in class_information.items():
        count = 0
        for member in member_information:
            if member[1] == key:
                count += 1
        text += f"{key}: {information[0]} - {count}/{information[3]}\n"

    return text


#db functions
def get_trainer_info():
    trainer_info=trainer_data()
    tariner_name=dict()
    for row in trainer_info:
        tariner_name.setdefault(row[0], [])
        tariner_name[row[0]].append((row[1],row[2]))
    return tariner_name

def get_class_name():
    class_info=get_class_data()
    names=[]
    for id in class_info:
        if id[1] not in names:
            names.append(id[1])
    return names

def sub_names():
    sub_name=subscription_data()
    names=[]
    for row in sub_name:
        if row[1] not in names:
            names.append(row[1])
    return names

def class_datas():
    class_info=get_class_data()
    datas={}
    for data in class_info:
        datas.setdefault(data[0],[])
        datas[data[0]].append(data[1])
        datas[data[0]].append(data[2])
        datas[data[0]].append(data[3])
        datas[data[0]].append(data[4])
        datas[data[0]].append(data[-1])
    return  datas

def subs(name):
    sub_information = sub_datas()
    text = language['sub_info'].format(name) + '\n'
    text += '--------------------------------\n'
    for key,information in sub_information.items():
        if information[0] == name:
            text += (f"{key}: {language['name']}: {information[0]}, {language['sub_start']}: {information[1]}, {language['sub_end']}: {information[2]},{language['price']}: {information[3]}\n"
            )
    return text

def sub_detail(key):
    sub_information=sub_datas()
    value=sub_information[int(key)]
    text=f'{key}: {language["name"]}: {value[0]},{language["sub_start"]}: {value[1]} ,{language["sub_end"]}: {value[2]},{language["price"]}: {value[3]} \n'
    return text

def sub_datas():
    sub_info = subscription_data()
    datas = {}
    for data in sub_info:
        datas.setdefault(data[0], [])
        datas[data[0]].append(data[1])
        datas[data[0]].append(data[2])
        datas[data[0]].append(data[3])
        datas[data[0]].append(data[4])

    return datas


def reg_data(user_cid):
    register = registerd_data()
    for i in register:
        if i[2] == user_cid:
            return i[0]


#bot

#help
@bot.message_handler(commands=['help'])
def help_command(message):
    cid=message.chat.id
    log.info(f"User {cid} opened help")
    if cid in admin:
        text=language['help_menu']+'\n'
        text+='-----------------=\n'
        for command,desc in admin_command.items():
            text+=f'/{command}:{desc}\n'
        send_message(cid,text) 
    else:      
        text=language['help_menu']+'\n'
        text+='-----------------=\n'
        for command,desc in commands.items():
            text+=f'/{command}:{desc}\n'
        send_message(cid,text)  

#support
@bot.message_handler(commands=['support'])
def command_support_handler(message):
    cid = message.chat.id
    log.info(f"User {cid} asked for support")
    bot.copy_message(cid, des_channel_cid,message_id['support'])


#admin command
@bot.message_handler(commands=['remove_sub'])
def remove_sub_command(message):
    cid = message.chat.id
    log.info(f"User {cid} used /remove_sub")
    if cid not in admin:
        log.info(f"Warning: user {cid} tried an admin command but is not an admin")
        bot.copy_message(cid, des_channel_cid, message_id['dont_und'])
        return
    send_message(cid,classes())
    bot.copy_message(cid, des_channel_cid,message_id['s_i']) 
    remove_steps[cid] = 'sub'

@bot.message_handler(func=lambda message: remove_steps.get(message.chat.id) == 'sub')
def command_delete_sub(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the subscription id to delete")
    sub_id = int(message.text)
    delete_subscription_data(sub_id)
    log.info(f"Subscription deleted: id {sub_id}")
    bot.copy_message(cid, des_channel_cid,message_id['s_delete']) 
    remove_steps.pop(cid)






@bot.message_handler(commands=['add_trainer'])
def command_support_handler(message):
    cid = message.chat.id
    log.info(f"User {cid} used /add_trainer")
    if cid in admin:
        bot.copy_message(cid, des_channel_cid,message_id['t_name'])
        t_steps[cid]='TR'
    else:
         bot.copy_message(cid, des_channel_cid,message_id['dont_und'])  
         return

@bot.message_handler(func=lambda message:t_steps.get(message.chat.id)=='TR')
def command_get_full_name(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the trainer name")
    name=message.text
    t_data.setdefault(cid,{'name':None,'field':None,'addres':None,'phone':None})
    bot.copy_message(cid, des_channel_cid,message_id['t_field'])
    t_data[cid]['name']=name
    t_steps[cid] = 'tf'

@bot.message_handler(func=lambda message:t_steps.get(message.chat.id)=='tf')
def command_get_address(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the trainer field")
    field=message.text
    bot.copy_message(cid, des_channel_cid,message_id['t_addres'])
    t_data[cid]['field']=field
    t_steps[cid] = 'ta'

@bot.message_handler(func=lambda message:t_steps.get(message.chat.id)=='ta')
def command_get_address(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the trainer address")
    addres=message.text
    bot.copy_message(cid,des_channel_cid,message_id['t_phone'])
    t_data[cid]['addres']=addres
    t_steps[cid] = 'tp'


@bot.message_handler(func=lambda message:t_steps.get(message.chat.id)=='tp')
def command_get_phone_num(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the trainer phone")
    phone=message.text
    t_data[cid]['phone']=phone
    bot.copy_message(cid, des_channel_cid,message_id['t_add'])
    add_mem=insert_subscription_data(t_data[cid]['name'],
                              sub_data[cid]['field'],
                              sub_data[cid]['addres'],
                              sub_data[cid]['phone'])
    log.info(f"Trainer added: {t_data[cid]['name']}")
    t_data.pop(cid)
    t_steps.pop(cid)
@bot.message_handler(commands=['add_sub'])
def command_support_handler(message):
    cid = message.chat.id
    log.info(f"User {cid} used /add_sub")
    if cid in admin:
        bot.copy_message(cid, des_channel_cid,message_id['sub_name'])
        sub_steps[cid]='F'
    else:
         bot.copy_message(cid, des_channel_cid,message_id['dont_und'])  
         return

@bot.message_handler(func=lambda message:sub_steps.get(message.chat.id)=='F')
def command_get_full_name(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the subscription name")
    name=message.text
    sub_data.setdefault(cid,{'name':None,'start_date':None,'end_date':None,'price':None})
    bot.copy_message(cid, des_channel_cid,message_id['sub_s'])
    sub_data[cid]['name']=name
    sub_steps[cid] = 'G'

@bot.message_handler(func=lambda message:sub_steps.get(message.chat.id)=='G')
def command_get_address(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the subscription start date")
    start_date=message.text
    bot.copy_message(cid, des_channel_cid,message_id['sub_e'])
    sub_data[cid]['start_date']=start_date
    sub_steps[cid] = 'H'

@bot.message_handler(func=lambda message:sub_steps.get(message.chat.id)=='H')
def command_get_address(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the subscription end date")
    end_date=message.text
    bot.copy_message(cid,des_channel_cid,message_id['sub_p'])
    sub_data[cid]['end_date']=end_date
    sub_steps[cid] = 'I'


@bot.message_handler(func=lambda message:sub_steps.get(message.chat.id)=='I')
def command_get_phone_num(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the subscription price")
    price=message.text
    sub_data[cid]['price']=price
    bot.copy_message(cid, des_channel_cid,message_id['sub_db'])
    add_mem=insert_subscription_data(sub_data[cid]['name'],
                              sub_data[cid]['start_date'],
                              sub_data[cid]['end_date'],
                              sub_data[cid]['price'])
    log.info(f"Subscription added: {sub_data[cid]['name']}")
    sub_data.pop(cid)
    sub_steps.pop(cid)

@bot.message_handler(commands=['add_class'])
def command_support_handler(message):
    cid = message.chat.id
    log.info(f"User {cid} used /add_class")
    if cid in admin:
        bot.copy_message(cid,des_channel_cid,message_id['class_name'])
        
        class_steps[cid]='A'
    else:
         bot.copy_message(cid, des_channel_cid,message_id['dont_und'])   
         return

@bot.message_handler(func=lambda message:class_steps.get(message.chat.id)=='A')
def command_get_full_name(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the class name")
    name=message.text
    class_data.setdefault(cid,{'name':None,'time':None,'price':None,'capacity':None,'t_id':None})
    bot.copy_message(cid,des_channel_cid,message_id['class_t'])
    class_data[cid]['name']=name
    class_steps[cid] = 'B'

@bot.message_handler(func=lambda message:class_steps.get(message.chat.id)=='B')
def command_get_address(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the class time")
    time=message.text
    bot.copy_message(cid,des_channel_cid,message_id['class_p'])
    class_data[cid]['time']=time
    class_steps[cid] = 'C'

@bot.message_handler(func=lambda message:class_steps.get(message.chat.id)=='C')
def command_get_address(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the class price")
    price=int(message.text)
    class_data[cid]['price']=price
    bot.copy_message(cid,des_channel_cid,message_id['class_c'])
    
    class_steps[cid] = 'D'

@bot.message_handler(func=lambda message:class_steps.get(message.chat.id)=='D')
def command_get_address(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the class capacity")
    capacity=int(message.text)
    class_data[cid]['capacity']=capacity
    info=get_trainer_info()
    text=language['t_list']+'\n'
    text+='--------------------------\n'
    for id, trainers in info.items():
            text += f'{id}: {trainers}\n'
    send_message(cid,text)
    bot.copy_message(cid,des_channel_cid,message_id['class_t_id'])
    
    class_steps[cid] = 'E'



@bot.message_handler(func=lambda message:class_steps.get(message.chat.id)=='E')
def command_get_phone_num(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the class trainer id")
    t_id=message.text
    class_data[cid]['t_id']=t_id
    bot.copy_message(cid,des_channel_cid,message_id['add_c'])
    add_mem=insert_class_data(class_data[cid]['name'],
                              class_data[cid]['time'],
                              class_data[cid]['price'],
                              class_data[cid]['capacity'],
                              class_data[cid]['t_id'])
    log.info(f"Class added: {class_data[cid]['name']}")
    class_data.pop(cid)
    class_steps.pop(cid)


@bot.message_handler(commands=['add_admin'])
def start_command(message):    
    cid=message.chat.id
    log.info(f"User {cid} used /add_admin")
    if cid in admin:
        bot.copy_message(cid,des_channel_cid,message_id['cid_new'])
        admin_steps[cid]='AD'
    else:
         bot.copy_message(cid, des_channel_cid,message_id['dont_und'])  
         return

@bot.message_handler(func=lambda message:admin_steps.get(message.chat.id)=='AD')
def command_new_admin_cid(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the new admin id")
    new_admin_cid=int(message.text)
    global admin
    if cid not in admin:
        bot.copy_message(cid, des_channel_cid,message_id['dont_und']) 
        return
    admin.append(new_admin_cid)
    log.info(f"Admin added: {new_admin_cid}")
    bot.copy_message(cid,des_channel_cid,message_id['admin_added'])
    admin_steps.pop(cid)


        
@bot.message_handler(commands=['remove_admin'])
def start_command(message):    
    cid=message.chat.id
    log.info(f"User {cid} used /remove_admin")

    bot.copy_message(cid,des_channel_cid,message_id['cid_new'])
    admin_steps[cid]='RE'

@bot.message_handler(func=lambda message:admin_steps.get(message.chat.id)=='RE')
def command_new_admin_cid(message):
    cid = message.chat.id
    log.info(f"Admin {cid} sent the admin id to remove")
    admin_cid=int(message.text)
    if admin_cid not in admin:
        bot.copy_message(cid, des_channel_cid,message_id['dont_und'])  
        return
    
    admin.remove(admin_cid)
    log.info(f"Admin removed: {admin_cid}")
    bot.copy_message(cid,des_channel_cid,message_id['admin_removed'])
    admin_steps.pop(cid)


def command_get_full_name(cid):
    user_data.setdefault(cid,{'full_name':None,'adress':None,'phone_number':None})
    bot.copy_message(cid,des_channel_cid,message_id['r_name'])
    user_steps[cid] = 'adress'

@bot.message_handler(func=lambda message:user_steps.get(message.chat.id)=='adress')
def command_get_address(message):
    cid = message.chat.id
    log.info(f"User {cid} sent their full name")

    name=message.text
    bot.copy_message(cid,des_channel_cid,message_id['r_addres'])
    user_data[cid]['full_name']=name
    user_steps[cid] = 'phone'

@bot.message_handler(func=lambda message:user_steps.get(message.chat.id)=='phone')
def command_get_phone_num(message):
    cid = message.chat.id
    log.info(f"User {cid} sent their address")
    adress=message.text
    user_data[cid]['adress']=adress
    bot.copy_message(cid,des_channel_cid,message_id['r_phone'])
    user_steps[cid] = 'done'


@bot.message_handler(func=lambda message:user_steps.get(message.chat.id)=='done')
def command_register(message):
    cid = message.chat.id
    log.info(f"User {cid} sent their phone number")
    phone_number=message.text
    user_data[cid]['phone_number']=phone_number
    for i in shopping_card[cid].values():
        price=i[2]
    send_message(cid,language['recid'].format(user_data[cid]['full_name'],str(price)))
    user_steps[cid]='wait'


#start
@bot.message_handler(commands=['start'])
def start_command(message):    
    cid=message.chat.id
    log.info(f"User {cid} started the bot")
    if cid in admin:
         bot.copy_message(cid,des_channel_cid,message_id['admin_start'])
         return
    else:
        keyboard=ReplyKeyboardMarkup(resize_keyboard=True)
        keyboard.add(language['show_class'],language['show_sub'],language['trainer_list'],language['account'])
        bot.copy_message(cid,des_channel_cid,message_id['start'],reply_markup=keyboard)

         

@bot.message_handler(func=lambda message: message.text)
def button_handler(message):
    cid = message.chat.id
    log.info(f"User {cid} used the menu")
    markup = InlineKeyboardMarkup()
    remove_markup=ReplyKeyboardRemove()
    
    if message.text == language['show_class']:
        info = get_class_name()
        for name in info:
            markup.add(InlineKeyboardButton(name, callback_data=name))

        bot.copy_message(cid,des_channel_cid,message_id['classes'],reply_markup=markup)


    if message.text == language['show_sub']:
        bot.copy_message(cid,des_channel_cid,message_id['button_sub'],reply_markup=hideboard)
        subs=sub_names()
        for names in subs:
            markup.add(InlineKeyboardButton(names,callback_data=names))
        bot.copy_message(cid,des_channel_cid,message_id['subs'],reply_markup=markup)

    if message.text == language['trainer_list']:
        bot.copy_message(cid,des_channel_cid,message_id['button_tlist'],reply_markup=hideboard)
        info=get_trainer_info()
        text=language['t_list']+'\n'
        text+='--------------------------\n'
        for id, trainers in info.items():
            text += f'{id}: {trainers}\n'
        send_message(cid,text,reply_markup=markup) 

    if message.text == language['account']:
        bot.copy_message(cid,des_channel_cid,message_id['button_account'],reply_markup=hideboard)
        markup.add( InlineKeyboardButton(language['my_class'],callback_data=language['my_class']),
                   InlineKeyboardButton(language['my_sub'],callback_data=language['my_sub']))
        bot.copy_message(cid,des_channel_cid,message_id['subs'],reply_markup=markup)



@bot.callback_query_handler(func=lambda call:True)
def callback_handler(call):
    call_id=call.id
    cid=call.message.chat.id
    mid=call.message.message_id
    data=call.data
    log.info(f"User {cid} pressed button: {data}")
    sub_name=sub_names()
    class_name=get_class_name()
    ids_c=class_datas()
    ids_s=sub_datas()
    if data in class_name:
                class_info=classes(data)
                bot.answer_callback_query(call_id, language['button_pressed'].format(data))
                new_markup=class_markup(data)
                bot.edit_message_text (class_info,cid,mid,reply_markup=new_markup)

    elif data in sub_name:
            sub_info=subs(data)
            bot.answer_callback_query(call_id, language['button_pressed'].format(data))
            new_markup=sub_markup(data)
            bot.edit_message_text(sub_info,cid, mid, reply_markup=new_markup)

    elif  data.startswith('class:'):
            class_id = int(data.split(':')[-1].strip())
            class_info = class_detail(class_id)
            class_information = class_datas()
            member_information = all_each_class_data()
            count = 0
            for member in member_information:
                if member[1] == class_id:
                    count += 1
            if count >= class_information[class_id][3]:
                bot.answer_callback_query(call_id, 'ظرفیت این کلاس تکمیل است', show_alert=True)
                return
            c_data=class_datas()
            shopping_card.setdefault(cid,{})
            shopping_card[cid].setdefault(class_id,c_data[class_id])
            new_markup=end_markup()
            bot.answer_callback_query(call_id,language['button_pressed'].format(data))
            bot.edit_message_text(class_info,cid,mid,reply_markup=new_markup)

    elif data.startswith('sub:'):
        sub_id = int(data.split(':')[-1].strip())
        sub_info = sub_detail(sub_id)
        s_data = sub_datas()
        sub_shopping_card.setdefault(cid,{})
        sub_shopping_card[cid].setdefault(sub_id,s_data[sub_id])
        bot.answer_callback_query(call_id,language['button_pressed'].format(data))
        new_markup = end_markup()
        bot.edit_message_text(sub_info,cid,mid,reply_markup=new_markup)
    elif data == language['my_class']:
        bot.answer_callback_query(call_id)
        register_id = reg_data(cid)

        if register_id is None:
            bot.send_message(cid,language['no_class'])
        else:
            class_info = each_class_data(register_id)

            if not class_info:
                bot.send_message(cid,language['no_class'])
            else:
                text =language['your_class']+'\n'

                existing_classes = class_datas()
                for item in class_info:
                    class_id = item[0]
                    if class_id in existing_classes:
                        text += class_detail(class_id)

                bot.send_message(cid, text)

    elif data == language['my_sub']:
        bot.answer_callback_query(call_id)
        register_id = reg_data(cid)
        if register_id is None:
            bot.send_message(cid,language['no_sub'])
        else:
            sub_info = member_subscription_data(register_id)

            if not sub_info:
                bot.send_message(cid,language['no_sub'])
            else:
                text = language['your_sub']+'\n'

                existing_subs = sub_datas()
                for item in sub_info:
                    sub_id = item[0]
                    if sub_id in existing_subs:
                        text += sub_detail(sub_id)

                bot.send_message(cid, text)

    elif data.startswith(language['register']):
        bot.answer_callback_query(
            call_id,
            language['button_pressed'].format(language['register'])
        )

        if cid in sub_shopping_card:
            if cid in user_steps:
                bot.edit_message_text(language['ongoing'], cid, mid, reply_markup=None)
                return

            register_info = registerd_data()

            if any(cid == i[2] for i in register_info):
                member_info = member_data(cid)
                sub_price = int(list(sub_shopping_card[cid].values())[0][3])

                bot.edit_message_text(
                    language['recid'].format(member_info[0][1], str(sub_price)),
                    cid,
                    mid,
                    reply_markup=None
                )
                user_steps[cid] = 'wait_sub'

            else:
                bot.edit_message_text(
                    language['first'],
                    cid,
                    mid,
                    reply_markup=None
                )
                return

        elif cid in shopping_card:
            command_get_full_name(cid)
        
    elif data.startswith(language['cancel']):
        log.info(f"Registration cancelled by user {cid}")

        user_steps.pop(cid, None)
        shopping_card.pop(cid, None)
        sub_shopping_card.pop(cid, None)
        user_data.pop(cid, None)
        bot.answer_callback_query(call_id,language['button_pressed'].format(language['cancel']))
        bot.edit_message_text(language['cancel_m'],cid,mid,reply_markup=None)
    

    elif data.startswith(language['approved']+':'):
            user_cid=int(data.split(':')[-1])
            log.info(f"Receipt approved for user {user_cid}")
            bot.answer_callback_query(call_id,language['button_pressed'].format(language['approved']))
            try:
                if user_steps.get(user_cid) == 'wait_sub' and user_cid in sub_shopping_card:
                    sub_id = list(sub_shopping_card[user_cid].keys())[0]
                    regi_id = reg_data(user_cid)
                    owned_subs = [row[0] for row in member_subscription_data(regi_id)]
                    if sub_id not in owned_subs:
                        insert_member_subscription_data(sub_id, regi_id)
                    sub_shopping_card.pop(user_cid, None)
                elif user_cid in shopping_card:
                    if not member_data(user_cid):
                        insert_member_data(user_cid,user_data[user_cid]['full_name'],user_data[user_cid]['adress'],user_data[user_cid]['phone_number'])
                        log.info(f"New member registered: {user_data[user_cid]['full_name']}")
                    regi_id = reg_data(user_cid)
                    if regi_id is None:
                        regi_id = insert_registerd_data(datetime.datetime.now(),user_cid)
                    owned_classes = [row[0] for row in each_class_data(regi_id)]
                    for class_id in shopping_card[user_cid].keys():
                        if class_id not in owned_classes:
                            insert_each_class_data(class_id, regi_id)
                    shopping_card.pop(user_cid, None)
                    user_data.pop(user_cid, None)
                else:
                    log.info(f"Nothing to approve for user {user_cid}")
                    bot.edit_message_text(language['approved'],cid,mid,reply_markup=None)
                    return
            except Exception:
                log.exception(f"ERROR: could not save approval for user {user_cid}")
                send_message(cid, f"Could not save the approval for user {user_cid}. Check bot.log")
                return
            user_steps.pop(user_cid, None)
            bot.edit_message_text(language['approved'],cid,mid,reply_markup=None)
            send_message(user_cid,language['approve'])

    elif data.startswith('not_approved:'):
        user_cid = int(data.split(':')[-1])
        log.info(f"Receipt rejected for user {user_cid}")
        send_message(user_cid, language['not'])
        shopping_card.pop(user_cid, None)
        sub_shopping_card.pop(user_cid, None)
        user_data.pop(user_cid, None)
        user_steps.pop(user_cid, None)
        try:
            bot.answer_callback_query(call_id,language['button_pressed'].format(language['not_approved']))
            bot.edit_message_text(language['not_approved'],cid,mid,reply_markup=None)
        except Exception:
            log.exception(f"ERROR: could not update the admin message for user {user_cid}")



@bot.message_handler(content_types=['document'])
def content_type_document_handler(message):
    cid = message.chat.id
    log.info(f"User {cid} sent a document")
    if cid in user_steps:
        if user_steps[cid] == 'wait' or user_steps[cid] == 'wait_sub':
            file_id = message.document.file_id
            file_name = message.document.file_name
            file_info = bot.get_file(file_id)
            file_path = file_info.file_path
            content = bot.download_file(file_path)
            os.makedirs(os.path.join('Data', 'Documents', str(cid)), exist_ok=True)
            file_save_path = os.path.join('Data', 'Documents', str(cid), file_name)
            with open(file_save_path, 'wb') as f:
                f.write(content) 
            log.info(f"Receipt received from user {cid}")
            markup = InlineKeyboardMarkup()
            markup.add(
                    InlineKeyboardButton(language['approved'], callback_data=f'{language['approved']}:{str(cid)}'),
                    InlineKeyboardButton(language['not_approved'], callback_data=f'not_approved:{str(cid)}')
                )
            for admin_id in main_admin:
                    bot.forward_message(admin_id,cid,message.message_id)
                    send_message(admin_id,language['recid_m'],reply_markup=markup)

            send_message(cid,language['send_r'])

@bot.message_handler(content_types=['photo'])
def get_photo(message):
        cid=message.chat.id
        log.info(f"User {cid} sent a photo")
        if cid in user_steps:
            if user_steps[cid] == 'wait' or user_steps[cid] == 'wait_sub':
                file_id = message.photo[-1].file_id
                file_info = bot.get_file(file_id)
                file_path = file_info.file_path
                content = bot.download_file(file_path)
                file_name = str(time.time()).replace('.', '') + '.' + file_path.split('.')[-1]
                os.makedirs(os.path.join('Data', 'Documents', str(cid)), exist_ok=True)
                file_save_path = os.path.join('Data', 'Documents', str(cid), file_name)
                with open(file_save_path, 'wb') as f:
                    f.write(content) 
                log.info(f"Receipt received from user {cid}")
                markup = InlineKeyboardMarkup()
                markup.add(
                    InlineKeyboardButton(language['approved'], callback_data=f'{language['approved']}:{str(cid)}'),
                    InlineKeyboardButton(language['not_approved'], callback_data=f'not_approved:{str(cid)}')
                )
                for admin_id in main_admin:
                    bot.forward_message(admin_id,cid,message.message_id)
                    send_message(admin_id,language['recid_m'],reply_markup=markup)
                send_message(cid,language['send_r'])



    
@bot.message_handler(func=lambda message: True, content_types=['text'])
def command_default(m):
    log.info(f"User {m.chat.id} sent a message the bot did not understand")
    bot.copy_message(m.chat.id, des_channel_cid,message_id['dont_und'], reply_to_message_id=m.message_id)   

log.info('Bot started')
try:
    bot.infinity_polling(skip_pending=True)
except KeyboardInterrupt:
    log.info('Bot stopped')
except Exception:
    log.exception('ERROR: bot crashed')
    raise