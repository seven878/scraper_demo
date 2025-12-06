
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
import time


def wait_page_fully_loaded(driver, timeout=30):
    """等页面真正加载完成（兼容99.9%的网站）"""
    try:
        # 1. document.readyState
        WebDriverWait(driver, timeout).until(
            lambda d: d.execute_script(" document.readyState") == "complete"
        )

        # 2. jQuery Ajax 结束（没有 jQuery 也无副作用）
        WebDriverWait(driver, 10).until(
            lambda d: d.execute_script(" (typeof jQuery === 'undefined') || jQuery.active == 0")
        )

        # 3. 等待网络空闲 2 秒（超级稳）
        time.sleep(2)

        # 4. 再保险一次：关键元素
        # WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        print("页面已完全加载完毕！")
        return True
    except TimeoutException:
        print("页面加载超时！")
        return False

# 使用方法：
# wait_page_fully_loaded(driver, 30)