import streamlit as st
from api_calling import ans_generator
from PIL import Image

st.title("AI Code Debugger", anchor=False)
st.text("Upload the image of your code error")
st.divider()

with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload the photo of your code error here",
        type=['jpg', 'jpeg', 'png'],
        accept_multiple_files=True
    )

    pil_images = []

    if images:
        if len(images) > 3:
            st.error("Cannot upload more than 3 images")
        else:
            try:
                for img in images:
                    pil_img = Image.open(img)
                    pil_images.append(pil_img)

            except Exception as e:
                st.error(f"Error while processing images: {e}")
                pil_images = []  # reset on failure

            else:
                st.subheader("Uploaded images")
                col = st.columns(len(images))
                for i, image in enumerate(images):
                    with col[i]:
                        st.image(image)

    selected_option = st.selectbox(
        "How you want to solve the problem",
        ("Hints", "Solution with code"),
        index=None
    )

    pressed = st.button("Click the button to initiate AI", type='primary')


if pressed:
    if not images:
        st.error("You must upload image first")
    elif not selected_option:
        st.error("You must choose how you want to solve the problem")
    else:
        try:
            with st.container(border=True):
                with st.spinner("AI is generating"):
                    generated_ans = ans_generator(pil_images, selected_option)  # pass both args
                    st.markdown(generated_ans)

        except Exception as e:
            st.error(f"Something went wrong: {e}")