import streamlit as st
st.set_page_config(page_title='动物园', page_icon='🐕')
images = [
    {
        'url': 'https://wallpapercat.com/w/full/6/5/4/24272-1920x1440-desktop-hd-dog-wallpaper.jpg',
        'parm': '狗'
     },
    {
          'url': 'https://offloadmedia.feverup.com/secretldn.com/wp-content/uploads/2018/09/18092029/Sheep-scaled.jpg',
          'parm': '羊'
     },
    {
         'url': 'https://hips.hearstapps.com/hmg-prod/images/beautiful-smooth-haired-red-cat-lies-on-the-sofa-royalty-free-image-1678488026.jpg?crop=1xw:0.84415xh;center,top&resize=1200:*',
         'parm': '猫'
     }

]





if 'ind' not in st.session_state:
   st.session_state['ind'] = 0


def nextImg():
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)

st.image(images[st.session_state['ind']]['url'],caption=images[st.session_state['ind']]['parm'])
c1,c2 = st.columns(2)

def prevImg():
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)
with c1:
    st.button('上一张', on_click=prevImg, use_container_width=True)

with c2:
    st.button('下一张', on_click=nextImg,use_container_width=True)

