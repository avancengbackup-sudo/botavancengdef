from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    InputMediaPhoto
)

import os
import asyncio
from aiohttp import web

from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = os.getenv("BOT_TOKEN")
PORT=int(os.getenv("PORT",8080))
WEBHOOK_URL=os.getenv("WEBHOOK_URL")
LINK_MATRICULA = "https://t.me/Avancengp"


# -----------------------------
# FUNÇÃO DE EDIÇÃO DE TELA
# -----------------------------
async def editar_tela(query, imagem, texto, teclado):
    media = InputMediaPhoto(
        media=open(imagem, "rb"),
        caption=texto
    )

    await query.edit_message_media(
        media=media,
        reply_markup=teclado
    )


# -----------------------------
# START
# -----------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    teclado = InlineKeyboardMarkup([
        [InlineKeyboardButton("🎓 Quero conhecer os cursos", callback_data="MENU_CURSOS")],
        [InlineKeyboardButton("📚 Já Sou Aluno", callback_data="ALUNO")],
        [InlineKeyboardButton("🔄 Desejo Retomar os Estudos", callback_data="RETOMAR")],
        [InlineKeyboardButton("❓ Outras dúvidas", callback_data="DUVIDAS")]
    ])

    with open("imagens/inicio.jpg", "rb") as foto:
        await update.message.reply_photo(
            photo=foto,
            caption="🎓🧡 Bem-vindo(a) AvancENG+!\n\nPara que possamos te atender da melhor forma, selecione uma das opções abaixo:",
            reply_markup=teclado
        )


# -----------------------------
# MENU INÍCIO
# -----------------------------
async def menu_inicio(query):

    teclado = InlineKeyboardMarkup([
        [InlineKeyboardButton("🎓 Quero conhecer os cursos", callback_data="MENU_CURSOS")],
        [InlineKeyboardButton("📚 Já Sou Aluno", callback_data="ALUNO")],
        [InlineKeyboardButton("🔄 Desejo Retomar os Estudos", callback_data="RETOMAR")],
        [InlineKeyboardButton("❓ Outras dúvidas", callback_data="DUVIDAS")]
    ])

    await editar_tela(
        query,
        "imagens/inicio.jpg",
        "✴️ Bem-vindo(a) AvancENG+✴️\n\nPara que possamos te atender da melhor forma, selecione uma das opções abaixo:",
        teclado
    )


# -----------------------------
# MENU CURSOS
# -----------------------------
async def menu_cursos(query):

    teclado = InlineKeyboardMarkup([
        [InlineKeyboardButton("📘 Administração Processo-Gerencial", callback_data="CURSO_ADMIN")],
        [InlineKeyboardButton("💂 Pacote Vigilante 2026 (NR Essencial Dedicada)", callback_data="CURSO_LOG")],
        [InlineKeyboardButton("🔑 Pacote Agente de Portaria 2026 (NR Essencial Dedicada)", callback_data="CURSO_REC")],
        [InlineKeyboardButton("🚨 Pacote Segurança 2026 (NR Essencial Dedicada)", callback_data="CURSO_ALM")],
        [InlineKeyboardButton("📝 Outros Cursos (Normas Regulatórias Industriais) ", url="https://t.me/Avancengp?text=Ol%C3%A1%21%20Tenho%20interesse%20em%20adquirir%20minha%20qualifica%C3%A7%C3%A3o%20nas%20Normas%20Regulat%C3%B3rias%20Vigentes%20INSIRA%20A%20NORMA%20AQUI")],
        [InlineKeyboardButton("🏠 Voltar ao início", callback_data="INICIO")]
    ])

    await editar_tela(
        query,
        "imagens/inicio.jpg",
        "📚 Selecione o curso desejado:",
        teclado
    )


# -----------------------------
# CURSOS
# -----------------------------
async def curso_admin(query):

    teclado = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Matricule-se Agora", url="https://t.me/Avancengp?text=Ol%C3%A1%21%20Quero%20garantir%20a%20minha%20vaga%20no%20curso%20Administra%C3%A7%C3%A3o%20Processo-Gerencial")],
        [InlineKeyboardButton("🎁 Tenho um código de Resgate", url="https://t.me/Avancengp?text=Ol%C3%A1%21%20Tenho%20um%20c%C3%B3digo%20de%20resgate%20para%20o%20curso%20Administra%C3%A7%C3%A3o%20Processo-Gerencial%20INSIRA%20O%20C%C3%93DIGO")],
        [InlineKeyboardButton("❌ Cancelar Solicitação", callback_data="INICIO")],
        [InlineKeyboardButton("↩️ Menu anterior", callback_data="MENU_CURSOS")]
    ])

    await editar_tela(
        query,
        "imagens/administracao.jpg",
        "🎓 Fundamentos da Gestão Administrativa\n"
        "✔ Papel do profissional administrativo nas organizações\n"
        "✔ Postura, ética e conduta no ambiente corporativo\n"
        "✔ Organização e Rotinas Administrativas\n"
        "✔ Controle de documentos e arquivos\n"
        "✔ Gestão de informações e fluxos administrativos\n"
        "✔ Padronização de processos e procedimentos internos\n"
        "✔ Gestão de Processos e Apoio Operacional\n"
        "👥 Para quem é este curso?\n"
        "✔ Pessoas que desejam ingressar na área administrativa\n"
        "✔ Profissionais que desejam se qualificar ou atualizar seus conhecimentos\n"
        "✔ Profissionais que pretendem desenvolver competências em processos gerenciais\n"
        "✔ Formação prática, objetiva e 100% online.\n\n"
        "💰 Investimento de acesso com aulas e material: R$ 179,90\n\n"
        "📜 Emissão de certificado mediante taxa administrativa após a conclusão do curso.\n\n",
    teclado
)


async def curso_log(query):

    teclado = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Matricule-se Agora", url="https://t.me/Avancengp?text=Ol%C3%A1%21%20Quero%20garantir%20a%20minha%20vaga%20no%20curso%20Pacote%20Vigilante%202026%20%28NR%20Essencial%20Dedicada%29")],
        [InlineKeyboardButton("🎁 Tenho um código de Resgate", url="https://t.me/Avancengp?text=Ol%C3%A1%21%20Tenho%20um%20c%C3%B3digo%20de%20resgate%20para%20o%20curso%20Pacote%20Vigilante%202026%20%28NR%20Essencial%20Dedicada%29%20INSIRA%20O%20C%C3%93DIGO")],
        [InlineKeyboardButton("❌ Cancelar Solicitação", callback_data="INICIO")],
        [InlineKeyboardButton("↩️ Menu anterior", callback_data="MENU_CURSOS")]
    ])

    await editar_tela(
        query,
        "imagens/logistica.jpg",
        "💂 Vigilante\n\n"
        "✔ Contexto da Segurança Privada\n"
        "✔ Características da segurança patrimonial e preventiva\n"
        "✔ Introdução à segurança privada conforme diretrizes da NR-1\n"
        "✔ Função do Vigilante e Aspectos Legais\n"
        "✔ Atribuições do vigilante no ambiente profissional\n"
        "✔ Aplicação da Lei 7.102/83 na atividade de segurança privada\n"
        "✔ Direitos e deveres do profissional conforme princípios da NR-1\n"
        "✔ Postura profissional, disciplina e comportamento seguro conforme a NR-17\n\n"
        "👥 Para quem é este curso?\n"
        "✔ Pessoas que desejam ingressar na área de Segurança Privada\n"
        "✔ Profissionais que buscam qualificação ou atualização profissional\n"
        "✔ Formação prática, objetiva e 100% online.\n\n"
        "💰 Investimento de acesso com aulas e material: R$ 179,90\n\n"
        "📜 Emissão de certificado mediante taxa administrativa após a conclusão do curso.",
        teclado
    )


async def curso_rec(query):

    teclado = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Matricule-se Agora", url="https://t.me/Avancengp?text=Ol%C3%A1%21%20Quero%20garantir%20a%20minha%20vaga%20no%20curso%20Pacote%20Agente%20de%20Portaria%202026%20%28NR%20Essencial%20Dedicada%29")],
        [InlineKeyboardButton("🎁 Tenho um código de Resgate", url="https://t.me/Avancengp?text=Ol%C3%A1%21%20Tenho%20um%20c%C3%B3digo%20de%20resgate%20para%20o%20curso%20Pacote%20Agente%20de%20Portaria%202026%20%28NR%20Essencial%20Dedicada%29%20INSIRA%20O%20C%C3%93DIGO")],
        [InlineKeyboardButton("❌ Cancelar Solicitação", callback_data="INICIO")],
        [InlineKeyboardButton("↩️ Menu anterior", callback_data="MENU_CURSOS")]
    ])

    await editar_tela(
        query,
        "imagens/recepcao.jpg",
        "🚪 Agente de Portaria\n\n"
        "✔ Função do Porteiro e Agente de Portaria\n"
        "✔ Atuação em condomínios, empresas e ambientes corporativos\n"
        "✔ Aplicação das diretrizes da NR-1 (Disposições Gerais)\n"
        "✔ Responsabilidades e rotinas operacionais\n"
        "✔ Deveres e obrigações do profissional\n"
        "✔ Organização e execução das atividades de portaria\n"
        "✔ Ética, sigilo e responsabilidade profissional\n"
        "✔ Controle emocional e relacionamento interpessoal\n\n"
        "👥 Para quem é este curso?\n"
        "✔ Pessoas que desejam ingressar na área de Portaria e Controle de Acesso\n"
        "✔ Aspirantes à profissão de Porteiro ou Agente de Portaria\n"
        "✔ Profissionais que buscam qualificação ou atualização profissional\n"
        "✔ Formação prática, objetiva e 100% online.\n\n"
        "💰 Investimento de acesso com aulas e material: R$ 179,90\n\n"
        "📜 Emissão de certificado mediante taxa administrativa após a conclusão do curso.",
        teclado
    )


async def curso_alm(query):

    teclado = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Matricule-se Agora", url="https://t.me/Avancengp?text=Ol%C3%A1%21%20Quero%20garantir%20a%20minha%20vaga%20no%20curso%20Pacote%20Seguran%C3%A7a%202026%20%28NR%20Essencial%20Dedicada%29")],
        [InlineKeyboardButton("🎁 Tenho um código de Resgate", url="https://t.me/Avancengp?text=Ol%C3%A1%21%20Tenho%20um%20c%C3%B3digo%20de%20resgate%20para%20o%20curso%20Pacote%20Seguran%C3%A7a%202026%20%28NR%20Essencial%20Dedicada%29%20INSIRA%20O%20C%C3%93DIGO")],
        [InlineKeyboardButton("❌ Cancelar Solicitação", callback_data="INICIO")],
        [InlineKeyboardButton("↩️ Menu anterior", callback_data="MENU_CURSOS")]
    ])

    await editar_tela(
        query,
        "imagens/almoxarifado.jpg",
        "🚨 Segurança\n\n"
        "✔ Fundamentos da Segurança\n"
        "✔ Conceitos básicos da segurança privada\n"
        "✔ Segurança patrimonial, eventos e controle operacional\n"
        "✔ Organização do trabalho conforme a NR-1\n"
        "✔ Legislação e limites de atuação\n"
        "✔ Responsabilidades e conduta profissional\n"
        "✔ Controle de multidões e eventos\n"
        "✔ Técnicas de organização e prevenção\n"
        "✔ Comunicação eficiente e postura profissional conforme a NR-17\n\n"
        "👥 Para quem é este curso?\n"
        "✔ Profissionais que atuam ou desejam atuar em eventos, portarias e segurança patrimonial\n"
        "✔ Quem deseja fortalecer o currículo para novas oportunidades no mercado\n"
        "✔ Formação prática, objetiva e 100% online.\n\n"
        "💰 Investimento de acesso com aulas e material: R$ 179,90\n\n"
        "📜 Emissão de certificado mediante taxa administrativa após a conclusão do curso.",
        teclado
    )


# -----------------------------
# CALLBACKS
# -----------------------------
async def callbacks(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query
    await query.answer()

    if query.data == "INICIO":
        await menu_inicio(query)

    elif query.data == "MENU_CURSOS":
        await menu_cursos(query)

    elif query.data == "CURSO_ADMIN":
        await curso_admin(query)

    elif query.data == "CURSO_LOG":
        await curso_log(query)

    elif query.data == "CURSO_REC":
        await curso_rec(query)

    elif query.data == "CURSO_ALM":
        await curso_alm(query)

    elif query.data == "ALUNO":

        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("🆘 Entre em contato com o suporte", url="https://t.me/Avancengp?text=Ol%C3%A1!%20J%C3%A1%20sou%20aluno(a)%20e%20preciso%20de%20suporte.%20Minha%20matr%C3%ADcula%20%C3%A9:%20INSIRA%20SUA%20MATR%C3%8DCULA")],
            [InlineKeyboardButton("🏠 Voltar ao início", callback_data="INICIO")]
        ])

        await editar_tela(
            query,
            "imagens/inicio.jpg",
            "📚 Bem-vindo(a) Área do Aluno\n\nTenha sua matrícula em mãos para suporte.",
            teclado
        )

    elif query.data == "RETOMAR":

        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("🆘 Entre em contato com o suporte", url="https://t.me/Avancengp?text=Quero%20retomar%20meus%20estudos!%20Meu%20curso%20%C3%A9%20INSIRA%20O%20CURSO%20e%20minha%20matr%C3%ADcula%20%C3%A9%20INSIRA%20A%20MATR%C3%8DCULA")],
            [InlineKeyboardButton("🏠 Voltar ao início", callback_data="INICIO")]
        ])

        await editar_tela(
            query,
            "imagens/inicio.jpg",
            "🔄 Retomar Estudos\n\nTenha em mãos o Curso para retomada e sua matrícula.",
            teclado
        )

    elif query.data == "DUVIDAS":

        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("🆘 Entre em contato com o suporte", url="https://t.me/Avancengp?text=Ol%C3%A1%2C%20gostaria%20de%20tirar%20d%C3%BAvidas%20referente%20as%20qualifica%C3%A7%C3%B5es")],
            [InlineKeyboardButton("🏠 Voltar ao início", callback_data="INICIO")]
        ])

        await editar_tela(
            query,
            "imagens/inicio.jpg",
            "❓ Dúvidas\n\nPara retirar suas dúvidas, entre em contato  com o nosso suporte.",
            teclado
        )
# -----------------------------
# MAIN
# -----------------------------
app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(callbacks))

async def handle(request):
    data=await request.json()
    update=Update.de_json(data, app.bot)
    await app.process_update(update)
    return web.Response(text="ok")

async def start_webhook():
    await app.initialize()
    await app.start()
    await app.bot.delete_webhook(drop_pending_updates=True)
    await app.bot.set_webhook(f"{WEBHOOK_URL}/webhook")
    server=web.Application()
    server.router.add_post("/webhook",handle)
    runner=web.AppRunner(server)
    await runner.setup()
    site=web.TCPSite(runner,"0.0.0.0",PORT)
    await site.start()
    print("Bot iniciado Railway")
    try:
        await asyncio.Event().wait()
    finally:
        await app.stop()
        await app.shutdown()

if __name__=="__main__":
    asyncio.run(start_webhook())