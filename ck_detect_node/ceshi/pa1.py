from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os
import requests
from urllib.parse import urljoin
from PIL import Image
from io import BytesIO

# 配置 Chrome 驱动
chrome_options = Options()
chrome_options.add_argument("--headless")  # 不显示浏览器窗口
chrome_options.add_argument("--proxy-server=http://your_proxy_here")  # 替换为你的代理（如果需要）
chrome_options.add_argument("user-agent=your_user_agent_here")  # 替换为你的用户代理（如果需要）

# 配置 Service 对象
service = Service(executable_path='C:\softwear\qudong\geckodriver-v0.21.0-win64\\geckodriver.exe')  # 替换为你的 chromedriver 路径

# 使用新版初始化方式
driver = webdriver.Chrome(service=service, options=chrome_options)


# 创建保存图片的文件夹
def create_folder(folder_name):
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)


# 下载图片
def download_image(img_url, folder_name):
    try:
        response = requests.get(img_url)
        response.raise_for_status()  # 检查请求是否成功
        img = Image.open(BytesIO(response.content))
        img_name = os.path.join(folder_name, img_url.split('/')[-1])
        img.save(img_name)
        print(f"下载完成: {img_name}")
    except Exception as e:
        print(f"下载图片失败: {e}")


# 爬取网页中的所有图片
def scrape_images(url, folder_name):
    try:
        driver.get(url)

        # 等待页面加载完成
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.TAG_NAME, 'img')))

        # 滚动页面以加载更多图片
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

        # 等待更多图片加载
        WebDriverWait(driver, 20).until(EC.presence_of_all_elements_located((By.TAG_NAME, 'img')))

        # 查找所有 <img> 标签
        img_elements = driver.find_elements(By.TAG_NAME, 'img')
        img_urls = [img.get_attribute('src') or img.get_attribute('data-src') for img in img_elements]

        print(f"找到 {len(img_urls)} 张图片")

        for img_url in img_urls:
            if img_url:
                img_url = urljoin(url, img_url)
                print(f"正在下载图片: {img_url}")
                download_image(img_url, folder_name)
            else:
                print("未找到图片 URL")
    except Exception as e:
        print(f"爬取网页失败: {e}")
    finally:
        driver.quit()

if __name__ == "__main__":
    url = input("https://image.baidu.com/search/index?tn=baiduimage&ct=201326592&lm=-1&cl=2&ie=utf8&word=%E7%9C%9F%E4%BA%BA%E6%AF%94%E8%80%B6%E6%89%8B%E5%8A%BF%E5%9B%BE%E7%89%87&fr=ala&ala=1&alatpl=normal&pos=0&dyTabStr=MCwzLDEsMiwxMyw3LDYsNSwxMiw5")
    folder_name = input("C:/Users/小房/images")

    create_folder(folder_name)
    scrape_images(url, folder_name)
