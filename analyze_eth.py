from crypto_analysis_ai.crypto_analysis_ai import CryptoAnalysisAI

def analyze_eth():
    # 配置API密钥
    api_keys = {
        'birdeye_api_key': '5f8bf4b6f6d84d05949bb663f08ca6df',
        'coinmarketcap_api_key': '1636ff23-e9bb-4265-8e52-fd56d88adee5'
    }

    # 初始化分析器
    analyzer = CryptoAnalysisAI(api_keys)

    # 分析ETH
    print('正在分析ETH...')
    result = analyzer.analyze_token('ETH')

    if 'error' in result:
        print(f'分析出错：{result["error"]}')
    else:
        print('\n分析报告：')
        print(result['report'])

if __name__ == '__main__':
    analyze_eth()