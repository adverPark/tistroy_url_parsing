
from datetime import datetime
import requests as req
from bs4 import BeautifulSoup


def get_blog_name(blog_url):
    """ blog_url을 받아서 blog_name을 리턴해 주는 함수 """
    url = blog_url.replace('https://',"").replace('http://',"")
    blog_name = url.split('.')[0]
    return blog_name


def fetch_sitemap(blog_url):
    """
    블로그의 사이트맵 XML 파일을 가져옵니다.

    args:
        blog_url (str): 블로그 주소

    Returns:
        str: XML 내용 (성공시)
        None: 실패 시
    """

    print("사이트맵 가져오는 중")

    # 사이트맵 주소
    sitemap_url = f"{blog_url}sitemap.xml"
    print(f"시도 : {sitemap_url}")

    #웹에서 파일 가져오기
    response = req.get(sitemap_url, timeout=3)


    #성공했는지 확인
    if response.status_code == 200:
        print("성공")
        return response.text

    else:
        print(f"실패 : {response.status_code}")
        return None


def parse_sitemap(xml_text):
    """
    사이트맵 XML에서 모든 URL을 추출 합니다.

    Args:
        xml_text (str) : XML 텍스트

    Returns:
        list: URL 리스트
    """
    print("URL 추출중")

    soup = BeautifulSoup(xml_text, 'xml')
    loc_tags = soup.find_all('loc')

    all_urls = []

    for loc in loc_tags:
        url = loc.text
        all_urls.append(url)
    
    print(f"URL이 {len(all_urls)}개 있습니다.")
    return all_urls


def filter_post_urls(all_urls):
    """
    블로그 글의 URL만 필터링하고 최신순으로 정렬합니다.

    조건 : 숫자로 끝나는 URL

    Args:
        all_urls : 리스트

    Returns:
        list: 필터링 및 정렬된 글의 리스트 (최신순)
    """

    print("필터링 시작!")

    post_urls = []

    for url in all_urls:
        url = url.strip() # 혹시 모를 앞뒤 공백을 제거

        # URL의 마지막 부분을 가져오기 - "https://carbom.tistory.com/ "2334"
        last_part = url.split('/')[-1]
        # 숫자판단! 숫자면 블로그글!
        if last_part.isdigit():
            post_urls.append(url)

    # 숫자 기준으로 내림차순 정렬 (큰 숫자 = 최신 글이 위로)
    post_urls.sort(key=lambda url: int(url.split('/')[-1]), reverse=True)

    return post_urls


def save_file(urls, blog_url):
    """
    URL을 파일에 저장합니다.
    """

    blog_name = get_blog_name(blog_url)

    # 날자를 포함한 파일명을 위해
    timestamp = datetime.now().strftime("%y%m%d_%H%M%S")
    file_name = f"{blog_name}_{timestamp}.txt"

    with open(file_name, 'w', encoding='utf-8') as file:
        for url in urls:
            file.write(url + '\n')
        
        print(f"파일저장 : {file_name}")
        print(f"총 {len(urls)}개의 URL이 저장됨")
    
    return file_name



def main():
    program_name = "티스토리 URL 파싱 프로그램"
    print("=" * 50)
    print(f"{program_name}을 시작 합니다!")
    print("=" * 50)

    # 테스트할 블로그 url은 https://carbom.tistory.com/
    # 입력
    blog_url = input("수집하실 블로그 주소를 입력해 주세요! : ")
    # 사이트맵 가져오기
    sitemap_xml = fetch_sitemap(blog_url)
    # URL 추출
    all_urls = parse_sitemap(sitemap_xml)
    # 글 URL 필터
    filltered_post = filter_post_urls(all_urls)
    # 저장
    file_name = save_file(filltered_post, blog_url)



if __name__ == "__main__":
    main()
