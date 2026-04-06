# 成语接龙 —— 基于 LangChain Chain 实现（完全贴合你的案例）
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI

# 1. 连接你本地的 Qwen2.5（Ollama）
llm = ChatOpenAI(
    api_key="ollama",
    base_url="http://localhost:11434/v1",
    model="qwen2.5:0.5b",
    temperature=0.7  # 稍微灵活一点
)

# 2. 成语接龙规则提示词（严格约束模型）
prompt = ChatPromptTemplate.from_messages([
    ("system", """
你是一个专业的成语接龙助手，必须严格遵守规则：
1. 只回复【一个成语】，不要多余解释
2. 成语必须和上一个成语的【最后一个字读音相同】
3. 不能重复之前出现过的成语
4. 回复必须是4字正统成语
5. 如果接不上，回复：接不上
"""),
    ("user", "上一个成语：{last_idiom}")
])

# 3. 构造链（和案例 8.4 完全一样）
chain = prompt | llm | StrOutputParser()

# 4. 游戏主逻辑
def idiom_game():
    print("=" * 50)
    print(" 🎉 成语接龙游戏（基于 Qwen2.5 + LangChain Chain）")
    print("=" * 50)
    used_idioms = []

    # 初始成语
    last = input("\n请输入第一个成语：").strip()
    used_idioms.append(last)

    while True:
        # AI 接龙
        print("\n🤖 AI 思考中...")
        response = chain.invoke({"last_idiom": last})
        ai_idiom = response.strip()

        print(f"🤖 AI：{ai_idiom}")

        if ai_idiom == "接不上":
            print("\n🏆 你赢了！AI 接不上了！")
            break

        used_idioms.append(ai_idiom)

        # 用户接
        user_idiom = input("\n👉 请你接龙：").strip()
        used_idioms.append(user_idiom)
        last = user_idiom

# 开始游戏
if __name__ == "__main__":
    idiom_game()