# -*- coding: utf-8 -*-
# Text for every page, per language.

ADDRESS = "7901 4th St N, Suite 300<br>St. Petersburg, FL 33702<br>USA"
EMAIL = "support@the-dino-labs.com"
UPDATED = {"en": "17 December 2026", "pt-br": "17 de dezembro de 2026", "pt-pt": "17 de dezembro de 2026", "de": "17. Dezember 2026"}

LANGS = [
    # code, path prefix, html lang, label, og locale
    ("en", "", "en", "English", "en_US"),
    ("pt-br", "pt-br/", "pt-BR", "Português (Brasil)", "pt_BR"),
    ("pt-pt", "pt-pt/", "pt-PT", "Português (Portugal)", "pt_PT"),
    ("de", "de/", "de", "Deutsch", "de_DE"),
]
SHORT = {"en": "EN", "pt-br": "BR", "pt-pt": "PT", "de": "DE"}

T = {}

# ---------------------------------------------------------------- English
T["en"] = dict(
    skip="Skip to content",
    menu_label="Menu", menu_how="How it works", menu_private="Privacy", menu_get="Get the app",
    nav_privacy="Privacy", nav_support="Support", nav_legal="Legal notice",
    footer_made="Made by a woman, for women, with the support of The Dino Labs.",
    footer_med="Beware of Me is not a medical app and doesn't give medical advice.",
    lang_label="Language",
    home_title="Beware of Me: fair warning, with love",
    home_desc="Tell the people at home how your energy is today. One tap, in your own style, sent with any app. No account, and your data stays on your phone.",
    hero_h1='Fair warning, <span class="green">with love.</span>',
    hero_lead="Some days you're fully charged. Some days you're running on empty. Beware of Me lets the people at home know which one it is, before anyone asks the wrong question.",
    get_android="Get it on Google Play",
    get_msg="⚡ Fully charged today. One tap and I'm on your phone.", get_reply="Downloading now.",
    nf_msg="🪫 Running on empty. I can't find this page. The home page would help.",
    get_title="Get Beware of Me", get_h1='Get Beware of <span class="green">Me</span>',
    get_desc="Download Beware of Me on Google Play. Tell the people at home how your energy is today, in one tap. iPhone coming soon.",
    get_lead="Tell the people at home how your energy is today. One tap, in your own style.",
    get_qr_strong="Best on your phone.", get_qr="Scan the code to get the app.", get_qr_alt="QR code that opens this download page",
    soon="Out now on Android. iPhone coming soon.",
    get_ig="Follow {ig} on Instagram: humor for low battery days, and the news when we land on iPhone.",
    hero_alt="The Beware of Me app: How's your energy today? Low, I need help.",
    levels_h2="How's your energy today?",
    levels_p="Nobody runs at 100% every day. Pick your level and your look, add a reason or a small request if you like, and send it.", theme_label="How your energy looks",
    shots_alt=["Add a reason or a request", "Send it with any app", "Ready for PMS, period and perimenopause", "Message styles: caring, direct or playful"],
    private_link="Read the privacy policy",
    # support
    sup_title="Support", sup_desc="Help with Beware of Me, and how to reach us.",
    sup_lead="Something not working, or an idea for the app? Write to us. A real person reads every message.",
    sup_contact="Email us",
    faq_h2="Questions people ask",
    faq=[
        ("Do the people I send messages to need Beware of Me?", "No. They get a normal message in WhatsApp, Telegram, SMS, email or whichever app you pick."),
        ("I bought Plus. How do I get it on a new phone?", "Sign in with the same Google Play or App Store account, open Beware of Me, go to Settings and tap \u201cRestore purchases\u201d."),
        ("How do I move my history to a new phone?", "In Settings, export your data to a file, then import that file in the app on your new phone. We can't do this for you, because we never have your data."),
        ("How do I delete my data?", "In Settings, choose to erase all data. Uninstalling the app also deletes everything it stored on your phone."),
        ("Why does the app ask for my calendar?", "Only to show today's events on the main screen, if you want that. It reads your calendar on the phone and never sends it anywhere. You can say no."),
        ("Is Plus a subscription?", "No. Plus is a one-time purchase through Google Play or the App Store."),
        ("Can I change the language?", "Yes. In Settings you can change the app's language and, separately, the language your messages are sent in."),
    ],
    # legal notice
    leg_title="Legal notice", leg_desc="Who publishes Beware of Me and how to contact us.",
    leg_publisher="Beware of Me is published by", leg_contact="Contact", leg_rep="Represented by", leg_resp="Responsible for the content of this website",
    leg_disputes="We are not obliged or willing to take part in dispute resolution proceedings before a consumer arbitration board.",
    # privacy
    pr_title="Privacy policy", pr_desc="How Beware of Me handles your data: no account, no servers, no analytics. Your data stays on your phone.",
    pr_updated="Last updated",
    pr_summary_h="The short version",
    pr_summary=["No account and no sign-up.", "What you enter stays on your phone. We don't have servers that store it.", "No analytics, no ads, no tracking.", "Plus is paid through Google Play or the App Store. We only learn that a purchase happened."],
    pr=[
        ("Who we are", "<p>Beware of Me is an app by The Dino Labs LLC, {addr_inline}. We are the controller for the little data this policy covers. Contact: <a href=\"mailto:{email}\">{email}</a>.</p><p>This policy applies to the Beware of Me apps for Android and iOS and to this website. It is written with the EU General Data Protection Regulation (GDPR) and Brazil's Lei Geral de Proteção de Dados (LGPD) in mind.</p>"),
        ("What the app stores, and where", "<p>Everything you enter in the app stays on your phone: your name, energy levels, reasons, requests, notes, the people you send to, and your cycle and life-stage settings. Beware of Me has no account, no backend and no analytics, so none of it is sent to us.</p><p>If you use your phone's own backup (for example Google or iCloud backup), your phone may include app data in that backup. That backup is handled by Google or Apple under their own terms.</p>"),
        ("Calendar", "<p>If you allow it, the app reads your phone's calendar to show today's events. It only reads, on your phone, and never sends your events anywhere. You can refuse or withdraw this permission at any time in your phone's settings.</p>"),
        ("Sending messages", "<p>When you send a message, the app opens your phone's share options with the text ready, for example WhatsApp, Telegram, Signal, SMS, email or Stories. The app you choose sends the message under its own privacy policy. We never see your messages or who you send them to.</p>"),
        ("Purchases", "<p>Plus is bought through Google Play or the App Store. Google or Apple handle the payment and your payment details. The app only receives confirmation that Plus was bought and when, so it can unlock Plus on your phone. We don't receive your name, email or card details.</p>"),
        ("Health information", "<p>Cycle and life-stage settings (such as PMS, period, perimenopause or menopause) can be health data. They stay on your phone and are never shared with us or anyone else.</p>"),
        ("This website", "<p>This website uses no cookies, no analytics and no tracking, and loads no fonts or scripts from other companies. Like every website, the server that hosts it receives technical data when you visit, such as your IP address, browser and the page you asked for. The hosting provider uses this only to deliver the site and keep it secure, and keeps it for a short time.</p><p>If you email us, we use your email and what you write only to answer you, and delete it when it's no longer needed.</p>"),
        ("Your rights", "<p>Your app data is in your hands: in Settings you can export, import or erase it at any time, and uninstalling the app deletes it. Because we hold no data about you from the app, there is nothing for us to access, correct or delete on request. You can still contact us with any question.</p><p>Under the GDPR and the LGPD you have the right to access, correct, delete, restrict or object to the processing of your personal data, the right to data portability, and the right to complain to a data protection authority, such as the one where you live (in Brazil, the ANPD).</p>"),
        ("Age", "<p>Beware of Me is meant for people aged 16 and over.</p>"),
        ("Not medical advice", "<p>Beware of Me is not a medical app. It doesn't diagnose, treat or predict anything.</p>"),
        ("Changes", "<p>If the app changes how it handles data (for example, if we ever add optional accounts), we will update this policy before the change is released, and change the date at the top.</p>"),
    ],
    nf_title="Page not found", nf_p="This page doesn't exist. Fair warning given.", nf_home="Go to the home page",
)

# ---------------------------------------------------------------- Português (Brasil)
T["pt-br"] = dict(
    skip="Pular para o conteúdo",
    menu_label="Menu", menu_how="Como funciona", menu_private="Privacidade", menu_get="Baixar o app",
    nav_privacy="Privacidade", nav_support="Suporte", nav_legal="Aviso legal",
    footer_made="Feito por uma mulher, para mulheres, com o apoio da The Dino Labs.",
    footer_med="O Beware of Me não é um app médico e não dá conselhos médicos.",
    lang_label="Idioma",
    home_title="Beware of Me: aviso dado, com carinho",
    home_desc="Conte pra quem mora com você como está sua energia hoje. Um toque e pronto, com a sua cara e por qualquer app. Sem conta, e seus dados ficam no seu celular.",
    hero_h1='Aviso dado, <span class="green">com carinho.</span>',
    hero_lead="Tem dia que você está carregada. Tem dia que está zerada. O Beware of Me avisa a família qual é o caso, antes que alguém faça a pergunta errada.",
    get_android="Disponível no Google Play",
    get_msg="⚡ Carregada hoje. Um toque e já estou no seu celular.", get_reply="Baixando agora.",
    nf_msg="🪫 Zerada. Não achei esta página. A página inicial ajudaria.",
    get_title="Baixe o Beware of Me", get_h1='Baixe o Beware of <span class="green">Me</span>',
    get_desc="Baixe o Beware of Me no Google Play. Conte pra quem mora com você como está sua energia hoje, com um toque. Em breve para iPhone.",
    get_lead="Conte pra quem mora com você como está sua energia hoje. Um toque e pronto, com a sua cara.",
    get_qr_strong="Melhor no celular.", get_qr="Aponte a câmera para o código e baixe o app.", get_qr_alt="QR code que abre esta página de download",
    soon="Já disponível para Android. Em breve para iPhone.",
    get_ig="Siga {ig} no Instagram: humor para dias de bateria fraca, e o aviso quando chegar ao iPhone.",
    hero_alt="O app Beware of Me: Como está sua energia hoje? Fraca, preciso de ajuda.",
    levels_h2="Como está sua energia hoje?",
    levels_p="Ninguém está 100% todo dia. Escolha seu nível e seu tema, acrescente um motivo ou um pedido se quiser, e envie.", theme_label="Tema da mensagem",
    shots_alt=["Acrescente um motivo ou um pedido", "Envie por qualquer app", "Pronto para TPM, menstruação e perimenopausa", "Estilos de mensagem: carinhoso, direto ou bem-humorado"],
    private_link="Leia a política de privacidade",
    sup_title="Suporte", sup_desc="Ajuda com o Beware of Me e como falar com a gente.",
    sup_lead="Algo não funciona, ou tem uma ideia para o app? Escreva pra gente. Uma pessoa de verdade lê cada mensagem.",
    sup_contact="Mande um e-mail",
    faq_h2="Perguntas frequentes",
    faq=[
        ("Quem recebe minhas mensagens precisa ter o Beware of Me?", "Não. A pessoa recebe uma mensagem normal no WhatsApp, Telegram, SMS, e-mail ou no app que você escolher."),
        ("Comprei o Plus. Como uso no celular novo?", "Entre com a mesma conta do Google Play ou da App Store, abra o Beware of Me, vá em Configurações e toque em \u201cRestaurar compras\u201d."),
        ("Como passo meu histórico para um celular novo?", "Nas Configurações, exporte seus dados para um arquivo e importe esse arquivo no app do celular novo. Não conseguimos fazer isso por você, porque nunca temos seus dados."),
        ("Como apago meus dados?", "Nas Configurações, escolha apagar todos os dados. Desinstalar o app também apaga tudo o que ele guardou no celular."),
        ("Por que o app pede acesso ao calendário?", "Só para mostrar os compromissos do dia na tela principal, se você quiser. Ele lê o calendário no celular e nunca envia nada. Você pode dizer não."),
        ("O Plus é uma assinatura?", "Não. O Plus é uma compra única pelo Google Play ou pela App Store."),
        ("Posso mudar o idioma?", "Pode. Nas Configurações você muda o idioma do app e, separadamente, o idioma das mensagens enviadas."),
    ],
    leg_title="Aviso legal", leg_desc="Quem publica o Beware of Me e como falar com a gente.",
    leg_publisher="O Beware of Me é publicado por", leg_contact="Contato", leg_rep="Representada por", leg_resp="Responsável pelo conteúdo deste site",
    leg_disputes="Não somos obrigados nem nos dispomos a participar de procedimentos de resolução de litígios perante uma entidade de arbitragem de consumo.",
    pr_title="Política de privacidade", pr_desc="Como o Beware of Me trata seus dados: sem conta, sem servidores, sem estatísticas. Seus dados ficam no seu celular.",
    pr_updated="Última atualização",
    pr_summary_h="Resumindo",
    pr_summary=["Sem conta e sem cadastro.", "O que você registra fica no seu celular. Não temos servidores que guardam isso.", "Sem estatísticas, sem anúncios, sem rastreamento.", "O Plus é pago pelo Google Play ou pela App Store. Só ficamos sabendo que a compra aconteceu."],
    pr=[
        ("Quem somos", "<p>O Beware of Me é um app da The Dino Labs LLC, {addr_inline}. Somos o controlador dos poucos dados de que esta política trata. Contato: <a href=\"mailto:{email}\">{email}</a>.</p><p>Esta política vale para os apps Beware of Me para Android e iOS e para este site. Ela foi escrita levando em conta a Lei Geral de Proteção de Dados (LGPD) e o Regulamento Geral sobre a Proteção de Dados da UE (RGPD).</p>"),
        ("O que o app guarda, e onde", "<p>Tudo o que você registra no app fica no seu celular: seu nome, níveis de energia, motivos, pedidos, anotações, as pessoas para quem você envia e as configurações de ciclo e fase da vida. O Beware of Me não tem conta, servidor nem estatísticas, então nada disso é enviado para nós.</p><p>Se você usa o backup do próprio celular (por exemplo, backup do Google ou do iCloud), o celular pode incluir os dados do app nesse backup. Esse backup é tratado pelo Google ou pela Apple, conforme os termos deles.</p>"),
        ("Calendário", "<p>Se você permitir, o app lê o calendário do celular para mostrar os compromissos do dia. Ele só lê, no próprio celular, e nunca envia seus compromissos para lugar nenhum. Você pode recusar ou retirar essa permissão a qualquer momento nas configurações do celular.</p>"),
        ("Envio de mensagens", "<p>Quando você envia uma mensagem, o app abre as opções de compartilhamento do celular com o texto pronto, por exemplo WhatsApp, Telegram, Signal, SMS, e-mail ou stories. O app que você escolher envia a mensagem conforme a política de privacidade dele. Nunca vemos suas mensagens nem para quem você as envia.</p>"),
        ("Compras", "<p>O Plus é comprado pelo Google Play ou pela App Store. O Google ou a Apple cuidam do pagamento e dos seus dados de pagamento. O app só recebe a confirmação de que o Plus foi comprado e quando, para liberar o Plus no seu celular. Não recebemos seu nome, e-mail nem dados do cartão.</p>"),
        ("Dados de saúde", "<p>As configurações de ciclo e fase da vida (como TPM, menstruação, perimenopausa ou menopausa) podem ser dados de saúde. Elas ficam no seu celular e nunca são compartilhadas conosco nem com ninguém.</p>"),
        ("Este site", "<p>Este site não usa cookies, estatísticas nem rastreamento, e não carrega fontes ou scripts de outras empresas. Como todo site, o servidor que o hospeda recebe dados técnicos quando você o visita, como seu endereço IP, navegador e a página pedida. O provedor de hospedagem usa esses dados só para entregar o site e mantê-lo seguro, e os guarda por pouco tempo.</p><p>Se você nos mandar um e-mail, usamos seu endereço e o que você escreveu só para responder, e apagamos quando não for mais necessário.</p>"),
        ("Seus direitos", "<p>Os dados do app estão nas suas mãos: nas Configurações você pode exportar, importar ou apagar tudo a qualquer momento, e desinstalar o app apaga os dados. Como não temos nenhum dado seu vindo do app, não há o que acessar, corrigir ou apagar a pedido. Mesmo assim, você pode falar com a gente sobre qualquer dúvida.</p><p>Pela LGPD e pelo RGPD, você tem direito de acesso, correção, eliminação, bloqueio ou oposição ao tratamento dos seus dados pessoais, direito à portabilidade e direito de reclamar a uma autoridade de proteção de dados (no Brasil, a ANPD).</p>"),
        ("Idade", "<p>O Beware of Me é destinado a pessoas a partir de 16 anos.</p>"),
        ("Não é conselho médico", "<p>O Beware of Me não é um app médico. Ele não diagnostica, não trata e não prevê nada.</p>"),
        ("Mudanças", "<p>Se o app mudar a forma de tratar dados (por exemplo, se um dia houver contas opcionais), vamos atualizar esta política antes de a mudança ser lançada e mudar a data no topo.</p>"),
    ],
    nf_title="Página não encontrada", nf_p="Esta página não existe. Aviso dado.", nf_home="Ir para a página inicial",
)

# ---------------------------------------------------------------- Português (Portugal)
T["pt-pt"] = dict(
    skip="Saltar para o conteúdo",
    menu_label="Menu", menu_how="Como funciona", menu_private="Privacidade", menu_get="Obter a app",
    nav_privacy="Privacidade", nav_support="Apoio", nav_legal="Aviso legal",
    footer_made="Feito por uma mulher, para mulheres, com o apoio da The Dino Labs.",
    footer_med="O Beware of Me não é uma app médica e não dá conselhos médicos.",
    lang_label="Idioma",
    home_title="Beware of Me: aviso dado, com carinho",
    home_desc="Diga a quem vive consigo como está a sua energia hoje. Um toque e já está, ao seu estilo e por qualquer app. Sem conta, e os seus dados ficam no seu telemóvel.",
    hero_h1='Aviso dado, <span class="green">com carinho.</span>',
    hero_lead="Há dias em que está carregada. Há dias em que está sem bateria. O Beware of Me avisa a família de qual é o caso, antes que alguém faça a pergunta errada.",
    get_android="Obter no Google Play",
    get_msg="⚡ Carregada hoje. Um toque e fico no seu telemóvel.", get_reply="A instalar agora.",
    nf_msg="🪫 Sem bateria. Não encontrei esta página. A página inicial ajudava.",
    get_title="Obter o Beware of Me", get_h1='Obter o Beware of <span class="green">Me</span>',
    get_desc="Obtenha o Beware of Me no Google Play. Diga a quem vive consigo como está a sua energia hoje, com um toque. Brevemente para iPhone.",
    get_lead="Diga a quem vive consigo como está a sua energia hoje. Um toque e já está, ao seu estilo.",
    get_qr_strong="Melhor no telemóvel.", get_qr="Aponte a câmara ao código para obter a app.", get_qr_alt="Código QR que abre esta página de transferência",
    soon="Já disponível para Android. Brevemente para iPhone.",
    get_ig="Siga {ig} no Instagram: humor para dias de bateria fraca, e o aviso quando chegar ao iPhone.",
    hero_alt="A app Beware of Me: Como está a sua energia hoje? Em baixo, preciso de ajuda.",
    levels_h2="Como está a sua energia hoje?",
    levels_p="Ninguém está a 100% todos os dias. Escolha o seu nível e o seu tema, junte um motivo ou um pedido se quiser, e envie.", theme_label="Tema da mensagem",
    shots_alt=["Junte um motivo ou um pedido", "Envie por qualquer app", "Pronta para TPM, menstruação e perimenopausa", "Estilos de mensagem: carinhoso, direto ou bem-humorado"],
    private_link="Ler a política de privacidade",
    sup_title="Apoio", sup_desc="Ajuda com o Beware of Me e como nos contactar.",
    sup_lead="Algo não funciona, ou tem uma ideia para a app? Escreva-nos. Uma pessoa a sério lê cada mensagem.",
    sup_contact="Enviar e-mail",
    faq_h2="Perguntas frequentes",
    faq=[
        ("Quem recebe as minhas mensagens precisa de ter o Beware of Me?", "Não. Recebe uma mensagem normal no WhatsApp, Telegram, SMS, e-mail ou na app que escolher."),
        ("Comprei o Plus. Como o uso num telemóvel novo?", "Entre com a mesma conta do Google Play ou da App Store, abra o Beware of Me, vá a Definições e toque em \u201cRestaurar compras\u201d."),
        ("Como passo o histórico para um telemóvel novo?", "Nas Definições, exporte os seus dados para um ficheiro e importe esse ficheiro na app do telemóvel novo. Não o podemos fazer por si, porque nunca temos os seus dados."),
        ("Como apago os meus dados?", "Nas Definições, escolha apagar todos os dados. Desinstalar a app também apaga tudo o que ela guardou no telemóvel."),
        ("Porque é que a app pede acesso ao calendário?", "Só para mostrar os compromissos do dia no ecrã principal, se quiser. Lê o calendário no telemóvel e nunca o envia para lado nenhum. Pode recusar."),
        ("O Plus é uma subscrição?", "Não. O Plus é uma compra única no Google Play ou na App Store."),
        ("Posso mudar o idioma?", "Pode. Nas Definições muda o idioma da app e, à parte, a língua das mensagens enviadas."),
    ],
    leg_title="Aviso legal", leg_desc="Quem publica o Beware of Me e como nos contactar.",
    leg_publisher="O Beware of Me é publicado por", leg_contact="Contacto", leg_rep="Representada por", leg_resp="Responsável pelo conteúdo deste site",
    leg_disputes="Não estamos obrigados nem dispostos a participar em procedimentos de resolução de litígios perante uma entidade de resolução alternativa de litígios de consumo.",
    pr_title="Política de privacidade", pr_desc="Como o Beware of Me trata os seus dados: sem conta, sem servidores, sem estatísticas. Os seus dados ficam no seu telemóvel.",
    pr_updated="Última atualização",
    pr_summary_h="Em resumo",
    pr_summary=["Sem conta e sem registo.", "O que regista fica no seu telemóvel. Não temos servidores que o guardem.", "Sem estatísticas, sem anúncios, sem rastreamento.", "O Plus é pago no Google Play ou na App Store. Só sabemos que a compra aconteceu."],
    pr=[
        ("Quem somos", "<p>O Beware of Me é uma app da The Dino Labs LLC, {addr_inline}. Somos o responsável pelo tratamento dos poucos dados de que esta política trata. Contacto: <a href=\"mailto:{email}\">{email}</a>.</p><p>Esta política aplica-se às apps Beware of Me para Android e iOS e a este site. Foi escrita tendo em conta o Regulamento Geral sobre a Proteção de Dados (RGPD) e a Lei Geral de Proteção de Dados do Brasil (LGPD).</p>"),
        ("O que a app guarda, e onde", "<p>Tudo o que regista na app fica no seu telemóvel: o seu nome, níveis de energia, motivos, pedidos, notas, as pessoas a quem envia e as definições de ciclo e fase da vida. O Beware of Me não tem conta, servidor nem estatísticas, por isso nada disto nos é enviado.</p><p>Se usar a cópia de segurança do próprio telemóvel (por exemplo, do Google ou do iCloud), o telemóvel pode incluir os dados da app nessa cópia. Essa cópia é tratada pela Google ou pela Apple, segundo os termos delas.</p>"),
        ("Calendário", "<p>Se o permitir, a app lê o calendário do telemóvel para mostrar os compromissos do dia. Só lê, no próprio telemóvel, e nunca envia os seus compromissos para lado nenhum. Pode recusar ou retirar esta permissão a qualquer momento nas definições do telemóvel.</p>"),
        ("Envio de mensagens", "<p>Quando envia uma mensagem, a app abre as opções de partilha do telemóvel com o texto pronto, por exemplo WhatsApp, Telegram, Signal, SMS, e-mail ou stories. A app que escolher envia a mensagem segundo a sua própria política de privacidade. Nunca vemos as suas mensagens nem a quem as envia.</p>"),
        ("Compras", "<p>O Plus é comprado no Google Play ou na App Store. A Google ou a Apple tratam do pagamento e dos seus dados de pagamento. A app só recebe a confirmação de que o Plus foi comprado e quando, para o desbloquear no seu telemóvel. Não recebemos o seu nome, e-mail nem dados do cartão.</p>"),
        ("Dados de saúde", "<p>As definições de ciclo e fase da vida (como TPM, menstruação, perimenopausa ou menopausa) podem ser dados de saúde. Ficam no seu telemóvel e nunca são partilhadas connosco nem com ninguém.</p>"),
        ("Este site", "<p>Este site não usa cookies, estatísticas nem rastreamento, e não carrega tipos de letra nem scripts de outras empresas. Como em qualquer site, o servidor que o aloja recebe dados técnicos quando o visita, como o seu endereço IP, o navegador e a página pedida. O fornecedor de alojamento usa-os só para entregar o site e mantê-lo seguro, e guarda-os por pouco tempo.</p><p>Se nos enviar um e-mail, usamos o seu endereço e o que escreveu só para responder, e apagamos quando já não for necessário.</p>"),
        ("Os seus direitos", "<p>Os dados da app estão nas suas mãos: nas Definições pode exportar, importar ou apagar tudo a qualquer momento, e desinstalar a app apaga os dados. Como não temos nenhum dado seu vindo da app, não há nada que possamos consultar, corrigir ou apagar a pedido. Ainda assim, pode contactar-nos com qualquer dúvida.</p><p>Ao abrigo do RGPD e da LGPD, tem direito de acesso, retificação, apagamento, limitação ou oposição ao tratamento dos seus dados pessoais, direito à portabilidade e direito de apresentar reclamação a uma autoridade de controlo (em Portugal, a CNPD).</p>"),
        ("Idade", "<p>O Beware of Me destina-se a pessoas a partir dos 16 anos.</p>"),
        ("Não é aconselhamento médico", "<p>O Beware of Me não é uma app médica. Não diagnostica, não trata e não prevê nada.</p>"),
        ("Alterações", "<p>Se a app mudar a forma como trata dados (por exemplo, se um dia houver contas opcionais), atualizamos esta política antes de a alteração ser lançada e mudamos a data no topo.</p>"),
    ],
    nf_title="Página não encontrada", nf_p="Esta página não existe. Aviso dado.", nf_home="Ir para a página inicial",
)

# ---------------------------------------------------------------- Deutsch
T["de"] = dict(
    skip="Zum Inhalt springen",
    menu_label="Menü", menu_how="So geht’s", menu_private="Datenschutz", menu_get="App holen",
    nav_privacy="Datenschutz", nav_support="Hilfe", nav_legal="Impressum",
    footer_made="Von einer Frau, für Frauen, mit Unterstützung von The Dino Labs.",
    footer_med="Beware of Me ist keine medizinische App und gibt keinen medizinischen Rat.",
    lang_label="Sprache",
    home_title="Beware of Me: fair gewarnt, mit Liebe",
    home_desc="Sag deinen Leuten zu Hause, wie viel Energie du heute hast. Ein Tipp, in deinem Ton, über jede App. Kein Konto, deine Daten bleiben auf deinem Handy.",
    hero_h1='Fair gewarnt, <span class="green">mit Liebe.</span>',
    hero_lead="Manche Tage bist du voll aufgeladen. An anderen läuft nur noch der Notstrom. Beware of Me sagt deinen Leuten zu Hause, welcher Tag heute ist, bevor jemand die falsche Frage stellt.",
    get_android="Jetzt bei Google Play",
    get_msg="⚡ Heute voll aufgeladen. Ein Tipp, und ich bin auf deinem Handy.", get_reply="Lade ich sofort.",
    nf_msg="🪫 Akku leer. Diese Seite finde ich nicht. Die Startseite würde helfen.",
    get_title="Hol dir Beware of Me", get_h1='Hol dir Beware of <span class="green">Me</span>',
    get_desc="Hol dir Beware of Me bei Google Play. Sag deinen Leuten zu Hause mit einem Tipp, wie viel Energie du heute hast. Bald auch fürs iPhone.",
    get_lead="Sag deinen Leuten zu Hause, wie viel Energie du heute hast. Ein Tipp, in deinem Ton.",
    get_qr_strong="Am besten auf dem Handy.", get_qr="Scanne den Code und hol dir die App.", get_qr_alt="QR-Code, der diese Download-Seite öffnet",
    soon="Jetzt für Android. Bald auch fürs iPhone.",
    get_ig="Folge {ig} auf Instagram: Humor für Tage mit wenig Akku, und die Nachricht, sobald es die App fürs iPhone gibt.",
    hero_alt="Die App Beware of Me: Wie viel Energie hast du heute? Schwach, ich brauche Hilfe.",
    levels_h2="Wie viel Energie hast du heute?",
    levels_p="Niemand läuft jeden Tag auf 100 %. Wähle dein Level und dein Thema, füge einen Grund oder eine kleine Bitte hinzu, wenn du magst, und schick es los.", theme_label="Thema der Nachricht",
    shots_alt=["Füge einen Grund oder eine Bitte hinzu", "Schick es über jede App", "Bereit für PMS, Periode und Perimenopause", "Nachrichten-Stile: liebevoll, direkt oder mit Humor"],
    private_link="Zur Datenschutzerklärung",
    sup_title="Hilfe", sup_desc="Hilfe zu Beware of Me und wie du uns erreichst.",
    sup_lead="Etwas funktioniert nicht, oder du hast eine Idee für die App? Schreib uns. Jede Nachricht liest ein echter Mensch.",
    sup_contact="Schreib uns",
    faq_h2="Häufige Fragen",
    faq=[
        ("Brauchen die Empfänger Beware of Me?", "Nein. Sie bekommen eine ganz normale Nachricht per WhatsApp, Telegram, SMS, E-Mail oder über die App, die du wählst."),
        ("Ich habe Plus gekauft. Wie bekomme ich es auf ein neues Handy?", "Melde dich mit demselben Google Play- oder App Store-Konto an, öffne Beware of Me, geh in die Einstellungen und tippe auf \u201eKäufe wiederherstellen\u201c."),
        ("Wie nehme ich meinen Verlauf auf ein neues Handy mit?", "Exportiere deine Daten in den Einstellungen in eine Datei und importiere sie in der App auf dem neuen Handy. Wir können das nicht für dich machen, weil wir deine Daten nie haben."),
        ("Wie lösche ich meine Daten?", "Wähle in den Einstellungen „Alle Daten löschen“. Wenn du die App deinstallierst, wird ebenfalls alles gelöscht, was sie auf dem Handy gespeichert hat."),
        ("Warum fragt die App nach meinem Kalender?", "Nur um die Termine des Tages auf dem Startbildschirm zu zeigen, wenn du das möchtest. Sie liest den Kalender auf dem Handy und schickt ihn nirgendwohin. Du kannst Nein sagen."),
        ("Ist Plus ein Abo?", "Nein. Plus ist ein Einmalkauf über Google Play oder den App Store."),
        ("Kann ich die Sprache ändern?", "Ja. In den Einstellungen änderst du die Sprache der App und, getrennt davon, die Sprache deiner Nachrichten."),
    ],
    leg_title="Impressum", leg_desc="Wer Beware of Me herausgibt und wie du uns erreichst.",
    leg_publisher="Beware of Me wird herausgegeben von", leg_contact="Kontakt", leg_rep="Vertreten durch", leg_resp="Verantwortlich für den Inhalt dieser Website",
    leg_disputes="Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.",
    pr_title="Datenschutzerklärung", pr_desc="Wie Beware of Me mit deinen Daten umgeht: kein Konto, keine Server, keine Statistik. Deine Daten bleiben auf deinem Handy.",
    pr_updated="Stand",
    pr_summary_h="Kurz gesagt",
    pr_summary=["Kein Konto und keine Anmeldung.", "Was du eingibst, bleibt auf deinem Handy. Wir haben keine Server, die es speichern.", "Keine Statistik, keine Werbung, kein Tracking.", "Plus wird über Google Play oder den App Store bezahlt. Wir erfahren nur, dass ein Kauf stattgefunden hat."],
    pr=[
        ("Wer wir sind", "<p>Beware of Me ist eine App von The Dino Labs LLC, {addr_inline}. Wir sind Verantwortliche für die wenigen Daten, um die es in dieser Erklärung geht. Kontakt: <a href=\"mailto:{email}\">{email}</a>.</p><p>Diese Erklärung gilt für die Beware of Me Apps für Android und iOS und für diese Website. Sie berücksichtigt die Datenschutz-Grundverordnung (DSGVO) und das brasilianische Datenschutzgesetz (LGPD).</p>"),
        ("Was die App speichert, und wo", "<p>Alles, was du in der App eingibst, bleibt auf deinem Handy: dein Name, deine Energielevel, Gründe, Bitten, Notizen, die Personen, an die du sendest, und deine Einstellungen zu Zyklus und Lebensphase. Beware of Me hat kein Konto, keinen Server und keine Statistik, deshalb wird nichts davon an uns geschickt.</p><p>Wenn du das Backup deines Handys nutzt (zum Beispiel Google- oder iCloud-Backup), kann dein Handy die App-Daten in dieses Backup aufnehmen. Dafür gelten die Bedingungen von Google oder Apple.</p>"),
        ("Kalender", "<p>Wenn du es erlaubst, liest die App den Kalender deines Handys, um die Termine des Tages anzuzeigen. Sie liest nur, auf dem Handy, und schickt deine Termine nirgendwohin. Du kannst die Berechtigung jederzeit in den Einstellungen deines Handys ablehnen oder entziehen.</p>"),
        ("Nachrichten senden", "<p>Wenn du eine Nachricht sendest, öffnet die App die Teilen-Optionen deines Handys mit dem fertigen Text, zum Beispiel WhatsApp, Telegram, Signal, SMS, E-Mail oder Story. Die App, die du wählst, verschickt die Nachricht nach ihrer eigenen Datenschutzerklärung. Wir sehen deine Nachrichten nie, und auch nicht, an wen du sie schickst.</p>"),
        ("Käufe", "<p>Plus kaufst du über Google Play oder den App Store. Google oder Apple wickeln die Zahlung ab und verwalten deine Zahlungsdaten. Die App erhält nur die Bestätigung, dass und wann Plus gekauft wurde, um Plus auf deinem Handy freizuschalten. Wir erhalten weder deinen Namen noch deine E-Mail-Adresse noch Kartendaten.</p>"),
        ("Gesundheitsdaten", "<p>Einstellungen zu Zyklus und Lebensphase (etwa PMS, Periode, Perimenopause oder Menopause) können Gesundheitsdaten sein. Sie bleiben auf deinem Handy und werden nie mit uns oder anderen geteilt.</p>"),
        ("Diese Website", "<p>Diese Website verwendet keine Cookies, keine Statistik und kein Tracking und lädt keine Schriften oder Skripte anderer Firmen. Wie bei jeder Website erhält der Server, auf dem sie liegt, beim Besuch technische Daten wie deine IP-Adresse, deinen Browser und die aufgerufene Seite. Der Hosting-Anbieter nutzt sie nur, um die Website auszuliefern und sicher zu betreiben, und speichert sie nur kurz (Art. 6 Abs. 1 lit. f DSGVO).</p><p>Wenn du uns eine E-Mail schreibst, nutzen wir deine Adresse und deine Nachricht nur, um dir zu antworten, und löschen sie, wenn sie nicht mehr gebraucht werden.</p>"),
        ("Deine Rechte", "<p>Deine App-Daten hast du selbst in der Hand: In den Einstellungen kannst du sie jederzeit exportieren, importieren oder löschen, und beim Deinstallieren werden sie gelöscht. Da wir aus der App keine Daten über dich haben, gibt es bei uns nichts, worüber wir Auskunft geben, was wir berichtigen oder löschen könnten. Du kannst uns trotzdem jederzeit fragen.</p><p>Nach DSGVO und LGPD hast du das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Widerspruch und Datenübertragbarkeit sowie das Recht, dich bei einer Datenschutz-Aufsichtsbehörde zu beschweren, zum Beispiel an deinem Wohnort.</p>"),
        ("Alter", "<p>Beware of Me ist für Menschen ab 16 Jahren gedacht.</p>"),
        ("Kein medizinischer Rat", "<p>Beware of Me ist keine medizinische App. Sie stellt keine Diagnosen, behandelt nichts und sagt nichts voraus.</p>"),
        ("Änderungen", "<p>Wenn sich ändert, wie die App mit Daten umgeht (zum Beispiel, falls es einmal freiwillige Konten gibt), passen wir diese Erklärung an, bevor die Änderung erscheint, und ändern das Datum oben.</p>"),
    ],
    nf_title="Seite nicht gefunden", nf_p="Diese Seite gibt es nicht. Du bist gewarnt.", nf_home="Zur Startseite",
)

# ---- Redesign additions (landing page) ----
X = {
 "en": dict(
   today="Today", pick="Tap a level", sent_via="Sent with your preferred messaging app · only you need Beware of Me",
   steps_h2="One tap. No long texts.", steps=["Pick your level", "Add a reason or a request", "Send it with any app"],
   styles_h2="Same news. Your tone.", styles_p="Five message styles. With Plus, a different one for each person.", sample="Sample messages",
   styles=[("Caring", "💛 My battery's low today. A quiet evening would mean a lot."), ("Direct", "Low energy today. I need a quiet evening."), ("Playful", "🍫 Battery at 20%. Approach with snacks."), ("Few words", "Low. Quiet evening, please."), ("Poetic", "Running on a dim light today. Some quiet would help me glow again.")],
   priv_h2="Your levels stay on your phone.", priv_facts=["No account", "No tracking", "No ads", "No servers with your data"],
   langs_h2="Your language. Theirs too.", langs_p="Use the app in one language and send messages in another. Each person can get them in their own language: English for one, German or Portuguese for another.",
 ),
 "pt-br": dict(
   today="Hoje", pick="Toque num nível", sent_via="Enviado pelo seu app de mensagens preferido · só você precisa do Beware of Me",
   steps_h2="Um toque. Nada de textão.", steps=["Escolha seu nível", "Acrescente um motivo ou um pedido", "Envie por qualquer app"],
   styles_h2="A mesma notícia. No seu tom.", styles_p="Cinco estilos de mensagem. Com o Plus, um diferente para cada pessoa.", sample="Mensagens de exemplo",
   styles=[("Carinhoso", "💛 Minha bateria está fraca hoje. Uma noite tranquila faria toda a diferença."), ("Direto", "Pouca energia hoje. Preciso de uma noite tranquila."), ("Bem-humorado", "🍫 Bateria em 20%. Chegue com petiscos."), ("Poucas palavras", "Fraca. Noite tranquila, por favor."), ("Poético", "Hoje brilho com luz baixa. Um pouco de silêncio me ajuda a acender de novo.")],
   priv_h2="Seus níveis ficam no seu celular.", priv_facts=["Sem conta", "Sem rastreamento", "Sem anúncios", "Sem servidores com seus dados"],
   langs_h2="Seu idioma. E o deles.", langs_p="Use o app num idioma e envie as mensagens em outro. Cada pessoa pode receber no seu próprio idioma: inglês para uma, alemão ou português para outra.",
 ),
 "pt-pt": dict(
   today="Hoje", pick="Toque num nível", sent_via="Enviado pela sua app de mensagens preferida · quem recebe não precisa do Beware of Me",
   steps_h2="Um toque. Sem textos longos.", steps=["Escolha o seu nível", "Junte um motivo ou um pedido", "Envie por qualquer app"],
   styles_h2="A mesma notícia. No seu tom.", styles_p="Cinco estilos de mensagem. Com o Plus, um diferente para cada pessoa.", sample="Mensagens de exemplo",
   styles=[("Carinhoso", "💛 A minha bateria está em baixo hoje. Uma noite calma fazia toda a diferença."), ("Direto", "Pouca energia hoje. Preciso de uma noite calma."), ("Bem-humorado", "🍫 Bateria a 20%. Aproximar com snacks."), ("Poucas palavras", "Em baixo. Noite calma, por favor."), ("Poético", "Hoje brilho com luz fraca. Um pouco de sossego ajuda-me a acender outra vez.")],
   priv_h2="Os seus níveis ficam no seu telemóvel.", priv_facts=["Sem conta", "Sem rastreamento", "Sem anúncios", "Sem servidores com os seus dados"],
   langs_h2="A sua língua. E a deles.", langs_p="Use a app numa língua e envie as mensagens noutra. Cada pessoa pode receber na sua própria língua: inglês para uma, alemão ou português para outra.",
 ),
 "de": dict(
   today="Heute", pick="Tippe auf ein Level", sent_via="Mit deinem Lieblings-Messenger gesendet · nur du brauchst Beware of Me",
   steps_h2="Ein Tipp. Keine langen Texte.", steps=["Wähle dein Level", "Füge einen Grund oder eine Bitte hinzu", "Schick es über jede App"],
   styles_h2="Dieselbe Nachricht. Dein Ton.", styles_p="Fünf Nachrichten-Stile. Mit Plus für jede Person ein eigener.", sample="Beispielnachrichten",
   styles=[("Liebevoll", "💛 Mein Akku ist heute schwach. Ein ruhiger Abend würde mir viel bedeuten."), ("Direkt", "Wenig Energie heute. Ich brauche einen ruhigen Abend."), ("Mit Humor", "🍫 Akku bei 20 %. Nur mit Snacks nähern."), ("Kurz und knapp", "Schwach. Ruhiger Abend, bitte."), ("Poetisch", "Heute leuchte ich nur gedimmt. Ein wenig Ruhe, und ich strahle wieder.")],
   priv_h2="Deine Level bleiben auf deinem Handy.", priv_facts=["Kein Konto", "Kein Tracking", "Keine Werbung", "Keine Server mit deinen Daten"],
   langs_h2="Deine Sprache. Und ihre.", langs_p="Nutze die App in einer Sprache und schick Nachrichten in einer anderen. Jede Person kann sie in ihrer eigenen Sprache bekommen: Englisch für die eine, Deutsch oder Portugiesisch für die andere.",
 ),
}
for _c in X: T[_c].update(X[_c])

# Green keyword per heading (store screenshot style)
# ---- Home page: problem, privacy, features, Plus and difference ----
# Comparisons with other apps say "many", never "all" or a name. Checked on their own sites and store pages on 2027-01-01.
# plus_msgs and LV are word for word what the app says. assets/img/screen-empty-*.webp is its real main screen.
N = {
 "en": dict(
   hero_private="No account. Your levels stay on your phone.",
   prob_tag="Made by a woman, for women", prob_h2="Some days are hard to put into words.", prob_kw="hard to put into words.",
   prob_p="You know those days. Even explaining how you feel takes energy you don't have.",
   prob_a="Without a warning",
   prob_a_p="We've all typed it, because it's quicker than explaining. But then the people at home can only guess what would help you.",
   prob_b="With Beware of Me", prob_b_p="You tap your level and say what would help you. They get it as a message, and you don't have to explain.",
   prob_alt="The app's main screen with the battery on Empty",
   private_h2="What you feel is yours alone.", private_p="Your levels, your reasons and your cycle are saved only on your phone. The app has no server behind it, so not even we can see them.", private_points=[
     ("No account", "One less password to remember. Open the app and start. If you buy Plus, you pay with your Google account."),
     ("We never see your messages", "They go out through the app you pick. We don't know what you wrote, or to whom. That's between you and them."),
     ("No ads, no tracking", "Not in the free version either, because they also take away our energy."),
     ("Erase it any time", "Changed your mind? Export or delete everything in Settings. You don't have to ask anyone.")],
   feat_h2="Say it your way.", feat_kw="your way.", feats=[
     ("chat", "Send it with any app", "WhatsApp, Telegram, Signal, SMS, email or your Stories. You send it where you already talk."),
     ("tone", "Five message styles", "Caring, direct, playful, few words or poetic. You choose how you sound, even on a day when words are hard."),
     ("globe", "Your language, and theirs", "English, Português (Brasil), Português (Portugal) and Deutsch. Each person can get your message in their own."),
     ("list", "A reason and a request", "Bad sleep, stress, pain, hot flushes or a head full of to-dos. Then say what would help you, like a dinner you don't have to cook."),
     ("moon", "For every stage", "PMS and period, perimenopause or menopause. You can track your cycle too, or leave that off. You decide."),
     ("calendar", "Your days at a glance", "See how your week really went, with your past levels and a short summary. Today's events can come from your phone's calendar.")],
   plus_h2="Pay once, use forever.", plus_kw="Pay once,",
   plus_coffee="Less than a coffee. And it lasts a lot longer.",
   plus_p="The free app has all you need to give fair warning. Plus gives you more people, more styles and more choice. And there's no subscription to remember to cancel.",
   plus_ex1="Everyone gets their own message", plus_ex1_p="Your partner and your kids don't need the same words. Choose a style for each person once, and the app writes the message to match.", plus_msgs=[("Your partner", "🟠 Battery low today. Urgently looking for a charger."), ("The kids", "🟠 Mom's tired. Can you help tidy up and keep the noise down?")],
   plus_ex2="Show your energy in different ways", plus_ex2_p="Some days you're a turtle. Choose your look once in the app, and every message uses it from then on.", plus_own="Your own theme: you pick the emoji for each level",
   lv=["Full", "Half", "Low", "Empty"], plus_free="Free", plus_rows=[
     ("Favorite people", "1", "As many as you like"),
     ("Message style", "One for everyone", "One for each person"),
     ("Themes", "Battery and faces", "Weather, animals and your own theme too"),
     ("Ready-made phrases", "A starter set", "All of them"),
     ("Request kits", "1 ready-made and 1 of your own", "All of them, and as many of your own as you like"),
     ("Editing the text", "–", "Any message, before you send it"),
     ("How it arrives", "In the picture, with a small app mark", "Picture, picture and text, or text only. No app mark"),
     ("History", "The last 7 days", "All of it, with filters")],
   offer_h2="Buy Plus now, get every future Plus feature too.", offer_kw="every future Plus feature", offer_how="Free to download. You buy Plus in the app. Google Play handles the payment and shows the price in your currency.", cta="It's free. No account needed.", cta_soon="Coming soon to iPhone.",
   plus_offer="Launch offer, for a limited time", plus_offer_p="Buy Plus during the launch offer and every Plus feature we add later is yours at no extra cost.",
   diff_h2="What makes it different.", diff_kw="different.", diff_them="Many similar apps", diff_rows=[
     ("Who needs the app", "Both of you. You each install it and link up.", "Only you. The people you write to don't have to install it."),
     ("What they see", "What you track, in a shared view.", "The message you chose. Nothing goes out until you send it."),
     ("What it costs", "A monthly or yearly subscription.", "Free to use. Plus is one payment: {price} if you buy it now, €4.99 if you buy it later.")],
   diff_note="Based on the websites and store pages of similar apps, January 2027."),
 "pt-br": dict(
   hero_private="Sem conta. Seus níveis ficam no seu celular.",
   prob_tag="Feito por uma mulher, para mulheres", prob_h2="Tem dia difícil de pôr em palavras.", prob_kw="difícil de pôr em palavras.",
   prob_p="Você conhece esses dias. Até explicar como você está gasta uma energia que você não tem.",
   prob_a="Sem aviso",
   prob_a_p="Todas nós já respondemos isso, porque é mais rápido que explicar. Só que aí a família precisa adivinhar o que ajudaria você.",
   prob_b="Com o Beware of Me", prob_b_p="Você toca no seu nível e diz o que ajudaria. Quem você ama recebe numa mensagem, e você não precisa explicar.",
   prob_alt="A tela principal do app com a bateria zerada",
   private_h2="O que você sente é só seu.", private_p="Seus níveis, seus motivos e seu ciclo ficam guardados só no seu celular. O app não tem servidor por trás, então nem a gente consegue ver.", private_points=[
     ("Sem conta", "Uma senha a menos para lembrar. É abrir o app e começar. Se comprar o Plus, você paga pela sua conta Google."),
     ("Não vemos suas mensagens", "Elas saem pelo app que você escolher. Não sabemos o que você escreveu, nem para quem. Isso fica entre vocês."),
     ("Sem anúncios, sem rastreio", "Nem na versão grátis, porque eles também tiram a nossa energia."),
     ("Apague quando quiser", "Mudou de ideia? Exporte ou apague tudo nos Ajustes, sem pedir para ninguém.")],
   feat_h2="Do seu jeito.", feat_kw="seu jeito.", feats=[
     ("chat", "Envie por qualquer app", "WhatsApp, Telegram, Signal, SMS, e-mail ou seus stories. Você envia por onde vocês já conversam."),
     ("tone", "Cinco estilos de mensagem", "Carinhoso, direto, bem-humorado, poucas palavras ou poético. Você escolhe o tom, até no dia em que faltam palavras."),
     ("globe", "Seu idioma, e o deles", "Português (Brasil), Português (Portugal), English e Deutsch. Cada pessoa pode receber sua mensagem no idioma dela."),
     ("list", "Um motivo e um pedido", "Noite mal dormida, estresse, dor, calor ou cabeça cheia. Depois, diga o que ajudaria você, como um jantar que você não precise fazer."),
     ("moon", "Para cada fase", "TPM e menstruação, perimenopausa ou menopausa. Dá para acompanhar o ciclo também, ou deixar isso desligado. Você decide."),
     ("calendar", "Seus dias num olhar", "Veja como foi sua semana de verdade, com seus níveis passados e um resumo curto. Os compromissos de hoje podem vir do calendário do celular.")],
   plus_h2="Pague uma vez, use para sempre.", plus_kw="Pague uma vez,",
   plus_coffee="Menos que um café. E dura muito mais.",
   plus_p="O app grátis já dá conta do aviso. O Plus traz mais pessoas, mais estilos e mais escolha para você. E sem assinatura para lembrar de cancelar.",
   plus_ex1="Cada pessoa recebe a sua mensagem", plus_ex1_p="Seu parceiro ou parceira e as crianças não precisam das mesmas palavras. Escolha uma vez o estilo de cada pessoa, e o app escreve a mensagem de acordo.", plus_msgs=[("Seu parceiro ou parceira", "🟠 Bateria fraca hoje. Procurando uma tomada urgente."), ("As crianças", "🟠 A mãe tá cansada. Ajuda a arrumar e fazer menos barulho?")],
   plus_ex2="Mostre sua energia de outros jeitos", plus_ex2_p="Tem dia que você é tartaruga. Escolha seu tema uma vez no app, e toda mensagem já sai assim.", plus_own="Seu próprio tema: você escolhe o emoji de cada nível",
   lv=["Carre&shy;gada", "Pela metade", "Fraca", "Zerada"], plus_free="Grátis", plus_rows=[
     ("Pessoas favoritas", "1", "Quantas você quiser"),
     ("Estilo da mensagem", "Um para todo mundo", "Um para cada pessoa"),
     ("Temas", "Bateria e carinhas", "Também clima, bichos e seu próprio tema"),
     ("Frases prontas", "Uma seleção para começar", "Todas"),
     ("Kits de pedidos", "1 pronto e 1 seu", "Todos, e quantos seus você quiser"),
     ("Editar o texto", "–", "Qualquer mensagem, antes de enviar"),
     ("Como chega", "Na imagem, com uma pequena marca do app", "Imagem, imagem e texto ou só texto. Sem a marca do app"),
     ("Histórico", "Os últimos 7 dias", "Completo, com filtros")],
   offer_h2="Compre o Plus agora e leve tudo o que vier depois.", offer_kw="tudo o que vier depois.", offer_how="Baixar é grátis. O Plus você compra no app, e o pagamento é feito pelo Google Play.", cta="É grátis. E sem criar conta.", cta_soon="Em breve para iPhone.",
   plus_offer="Oferta de lançamento por tempo limitado", plus_offer_p="Compre o Plus durante a oferta de lançamento e todos os recursos que entrarem no Plus depois são seus, sem pagar nada a mais.",
   diff_h2="O que ele tem de diferente.", diff_kw="diferente.", diff_them="Muitos apps parecidos", diff_rows=[
     ("Quem precisa do app", "Os dois. Cada um instala e vocês se conectam.", "Só você. Quem recebe a mensagem não precisa instalar nada."),
     ("O que a pessoa vê", "O que você registra, numa tela compartilhada.", "A mensagem que você escolheu. Nada sai sem você enviar."),
     ("Quanto custa", "Uma assinatura por mês ou por ano.", "Grátis para usar. O Plus é um pagamento só: {price} se comprar agora, R$\u00a014,90 se comprar depois.")],
   diff_note="Com base nos sites e nas páginas de loja de apps parecidos, janeiro de 2027."),
 "pt-pt": dict(
   hero_private="Sem conta. Os seus níveis ficam no seu telemóvel.",
   prob_tag="Feito por uma mulher, para mulheres", prob_h2="Há dias difíceis de pôr em palavras.", prob_kw="difíceis de pôr em palavras.",
   prob_p="Conhece esses dias. Até explicar como se sente gasta uma energia que não tem.",
   prob_a="Sem aviso",
   prob_a_p="Todas nós já respondemos isto, porque é mais rápido do que explicar. Mas assim a família tem de adivinhar o que a ajudava.",
   prob_b="Com o Beware of Me", prob_b_p="Toca no seu nível e diz o que ajudava. As suas pessoas recebem numa mensagem, e não tem de explicar nada.",
   prob_alt="O ecrã principal da app com a bateria descarregada",
   private_h2="O que sente é só seu.", private_p="Os seus níveis, os seus motivos e o seu ciclo ficam guardados só no seu telemóvel. A app não tem nenhum servidor por trás, por isso nem nós conseguimos ver.", private_points=[
     ("Sem conta", "Menos uma palavra-passe para decorar. É abrir a app e começar. Se comprar o Plus, paga com a sua conta Google."),
     ("Não vemos as suas mensagens", "Seguem pela app que escolher. Não sabemos o que escreveu, nem a quem. Isso fica entre vocês."),
     ("Sem anúncios, sem rastreio", "Nem na versão gratuita, porque também nos tiram energia."),
     ("Apague quando quiser", "Mudou de ideias? Exporte ou apague tudo nas Definições, sem pedir a ninguém.")],
   feat_h2="À sua maneira.", feat_kw="sua maneira.", feats=[
     ("chat", "Envie por qualquer app", "WhatsApp, Telegram, Signal, SMS, e-mail ou as suas stories. Envia por onde já conversam."),
     ("tone", "Cinco estilos de mensagem", "Carinhoso, direto, bem-humorado, poucas palavras ou poético. O tom é escolha sua, até no dia em que faltam as palavras."),
     ("globe", "A sua língua, e a deles", "Português (Portugal), Português (Brasil), English e Deutsch. Cada pessoa pode receber a sua mensagem na língua dela."),
     ("list", "Um motivo e um pedido", "Noite mal dormida, stress, dor, calor ou cabeça cheia. Depois, diga o que a ajudava, como um jantar que não tenha de fazer."),
     ("moon", "Para cada fase", "TPM e menstruação, perimenopausa ou menopausa. Também pode acompanhar o ciclo, ou deixar isso desligado. A escolha é sua."),
     ("calendar", "Os seus dias num relance", "Veja como foi mesmo a sua semana, com os níveis passados e um resumo curto. Os compromissos de hoje podem vir do calendário do telemóvel.")],
   plus_h2="Pague uma vez, use para sempre.", plus_kw="Pague uma vez,",
   plus_coffee="Menos do que um café. E dura muito mais.",
   plus_p="A app gratuita chega bem para dar o aviso. O Plus traz-lhe mais pessoas, mais estilos e mais escolha. E sem subscrição para se lembrar de cancelar.",
   plus_ex1="Cada pessoa recebe a sua mensagem", plus_ex1_p="O seu parceiro ou parceira e as crianças não precisam das mesmas palavras. Escolha uma vez o estilo de cada pessoa, e a app escreve a mensagem a condizer.", plus_msgs=[("O seu parceiro ou parceira", "🟠 Bateria fraca hoje. À procura de uma tomada urgente."), ("Os miúdos", "🟠 A mãe está cansada. Ajudam a arrumar e a fazer menos barulho?")],
   plus_ex2="Mostre a sua energia de outras formas", plus_ex2_p="Há dias em que é uma tartaruga. Escolha o seu tema uma vez na app, e todas as mensagens seguem assim.", plus_own="O seu próprio tema: escolhe o emoji de cada nível",
   lv=["Carre&shy;gada", "Pela metade", "Fraca", "Des&shy;carre&shy;gada"], plus_free="Grátis", plus_rows=[
     ("Pessoas favoritas", "1", "Quantas quiser"),
     ("Estilo da mensagem", "Um para toda a gente", "Um para cada pessoa"),
     ("Temas", "Bateria e carinhas", "Também tempo, animais e o seu próprio tema"),
     ("Frases prontas", "Uma seleção para começar", "Todas"),
     ("Kits de pedidos", "1 pronto e 1 seu", "Todos, e quantos seus quiser"),
     ("Editar o texto", "–", "Qualquer mensagem, antes de enviar"),
     ("Como chega", "Na imagem, com uma pequena marca da app", "Imagem, imagem e texto ou só texto. Sem a marca da app"),
     ("Histórico", "Os últimos 7 dias", "Completo, com filtros")],
   offer_h2="Compre o Plus agora e fique com tudo o que vier depois.", offer_kw="tudo o que vier depois.", offer_how="A app é gratuita. O Plus compra-se na app, e o pagamento é feito pelo Google Play.", cta="É grátis. E sem criar conta.", cta_soon="Brevemente para iPhone.",
   plus_offer="Oferta de lançamento por tempo limitado", plus_offer_p="Compre o Plus durante a oferta de lançamento e todas as funcionalidades acrescentadas ao Plus mais tarde ficam suas, sem pagar mais nada.",
   diff_h2="O que tem de diferente.", diff_kw="diferente.", diff_them="Muitas apps semelhantes", diff_rows=[
     ("Quem precisa da app", "Os dois. Cada um instala e ligam-se um ao outro.", "Só quem envia. Quem recebe a mensagem não tem de instalar nada."),
     ("O que a pessoa vê", "O que regista, num ecrã partilhado.", "A mensagem que escolheu. Nada sai sem a enviar."),
     ("Quanto custa", "Uma subscrição por mês ou por ano.", "Grátis para usar. O Plus é um só pagamento: {price} se comprar agora, 4,99\u00a0€ se comprar mais tarde.")],
   diff_note="Com base nos sites e nas páginas de loja de apps semelhantes, janeiro de 2027."),
 "de": dict(
   hero_private="Kein Konto. Deine Level bleiben auf deinem Handy.",
   prob_tag="Von einer Frau, für Frauen", prob_h2="Manche Tage lassen sich schwer in Worte fassen.", prob_kw="schwer in Worte fassen.",
   prob_p="Du kennst diese Tage. Schon zu erklären, wie es dir geht, kostet Energie, die du nicht hast.",
   prob_a="Ohne Vorwarnung",
   prob_a_p="Das haben wir alle schon geschrieben, weil es schneller geht als Erklären. Aber dann können die anderen zu Hause nur raten, was dir helfen würde.",
   prob_b="Mit Beware of Me", prob_b_p="Du tippst auf dein Level und sagst, was dir helfen würde. Deine Leute bekommen es als Nachricht, und du musst nichts erklären.",
   prob_alt="Der Hauptbildschirm der App mit leerem Akku",
   private_h2="Was du fühlst, gehört nur dir.", private_p="Deine Level, deine Gründe und dein Zyklus werden nur auf deinem Handy gespeichert. Hinter der App steht kein Server, also können nicht einmal wir sie sehen.", private_points=[
     ("Kein Konto", "Ein Passwort weniger im Kopf. App öffnen und loslegen. Plus bezahlst du über dein Google-Konto."),
     ("Wir sehen deine Nachrichten nie", "Sie gehen über die App raus, die du auswählst. Wir wissen nicht, was du schreibst oder wem. Das bleibt unter euch."),
     ("Keine Werbung, kein Tracking", "Auch nicht in der kostenlosen Version, denn das kostet uns auch nur Energie."),
     ("Jederzeit löschbar", "Anders überlegt? Exportiere oder lösche alles in den Einstellungen. Du musst niemanden fragen.")],
   feat_h2="In deinem Ton.", feat_kw="deinem Ton.", feats=[
     ("chat", "Schick es über jede App", "WhatsApp, Telegram, Signal, SMS, E-Mail oder deine Story. Du schickst es dort, wo ihr sowieso schreibt."),
     ("tone", "Fünf Nachrichten-Stile", "Liebevoll, direkt, mit Humor, kurz und knapp oder poetisch. Du bestimmst den Ton, auch an Tagen, an denen dir die Worte fehlen."),
     ("globe", "Deine Sprache, und ihre", "Deutsch, English, Português (Brasil) und Português (Portugal). Jede Person kann deine Nachricht in ihrer eigenen Sprache bekommen."),
     ("list", "Ein Grund und eine Bitte", "Schlecht geschlafen, Stress, Schmerzen, Hitzewallungen oder Kopf voll. Dann sagst du, was dir helfen würde, zum Beispiel ein Abendessen, das du nicht kochen musst."),
     ("moon", "Für jede Phase", "PMS und Periode, Perimenopause oder Menopause. Du kannst auch deinen Zyklus festhalten oder das auslassen. Du entscheidest."),
     ("calendar", "Deine Tage auf einen Blick", "Sieh, wie deine Woche wirklich war, mit deinen früheren Leveln und einer kurzen Zusammenfassung. Die Termine von heute können aus deinem Handykalender kommen.")],
   plus_h2="Einmal zahlen, für immer nutzen.", plus_kw="Einmal zahlen,",
   plus_coffee="Weniger als ein Kaffee. Und hält viel länger.",
   plus_p="Zum Vorwarnen reicht die kostenlose App. Plus bringt dir mehr Personen, mehr Stile und mehr Auswahl. Und kein Abo, an dessen Kündigung du denken musst.",
   plus_ex1="Jede Person bekommt ihre eigene Nachricht", plus_ex1_p="Dein Partner oder deine Partnerin und die Kinder brauchen nicht dieselben Worte. Wähl einmal den Stil für jede Person, und die App schreibt die Nachricht passend dazu.", plus_msgs=[("Dein Partner oder deine Partnerin", "🟠 Akku heute schwach. Suche dringend eine Steckdose."), ("Die Kinder", "🟠 Mama ist müde. Helft ihr beim Aufräumen und seid etwas leiser?")],
   plus_ex2="Zeig deine Energie auf verschiedene Arten", plus_ex2_p="An manchen Tagen bist du eine Schildkröte. Wähl dein Thema einmal in der App, und jede Nachricht nutzt es.", plus_own="Dein eigenes Thema: du wählst das Emoji für jedes Level",
   lv=["Voll", "Halb", "Schwach", "Leer"], plus_free="Kostenlos", plus_rows=[
     ("Lieblingspersonen", "1", "So viele du willst"),
     ("Nachrichten-Stil", "Einer für alle", "Einer für jede Person"),
     ("Themen", "Akku und Gesichter", "Auch Wetter, Tiere und dein eigenes Thema"),
     ("Fertige Sätze", "Eine Auswahl zum Start", "Alle"),
     ("Bitten-Kits", "1 fertiges und 1 eigenes", "Alle, und so viele eigene du willst"),
     ("Text bearbeiten", "–", "Jede Nachricht, vor dem Senden"),
     ("Wie sie ankommt", "Im Bild, mit kleinem App-Hinweis", "Bild, Bild und Text oder nur Text. Ohne App-Hinweis"),
     ("Verlauf", "Die letzten 7 Tage", "Komplett, mit Filtern")],
   offer_h2="Hol dir Plus jetzt und bekomm alle künftigen Plus-Funktionen dazu.", offer_kw="alle künftigen Plus-Funktionen", offer_how="Der Download ist kostenlos. Plus kaufst du in der App, bezahlt wird über Google Play.", cta="Kostenlos. Und ganz ohne Konto.", cta_soon="Bald auch für iPhone.",
   plus_offer="Einführungsangebot, nur für kurze Zeit", plus_offer_p="Kauf Plus während des Einführungsangebots, und alle Plus-Funktionen, die später dazukommen, gehören dir ohne Aufpreis.",
   diff_h2="Was hier anders ist.", diff_kw="anders", diff_them="Viele ähnliche Apps", diff_rows=[
     ("Wer die App braucht", "Ihr beide. Jeder installiert sie, dann verbindet ihr euch.", "Nur du. Wer deine Nachricht bekommt, muss nichts installieren."),
     ("Was die anderen sehen", "Was du einträgst, in einer gemeinsamen Ansicht.", "Die Nachricht, die du ausgesucht hast. Ohne dein Senden geht nichts raus."),
     ("Was es kostet", "Ein Abo pro Monat oder Jahr.", "Kostenlos nutzbar. Plus zahlst du einmal: {price}, wenn du es jetzt kaufst, 4,99\u00a0€, wenn du es später kaufst.")],
   diff_note="Nach den Websites und Store-Seiten ähnlicher Apps, Januar 2027."),
}
# Energy levels exactly as the app names them: name, small line, message.
LV = {
 "en": [('Full', 'Up for anything', "🟢 Battery full today. I'm good today, let's make the most of it."), ('Half', 'Working, no extras', "🟡 Battery half today. I'm OK, just no extras today."), ('Low', 'I need help', '🟠 Battery low today. Today I need a little help and care.'), ('Empty', 'Survival mode', '🔴 Battery empty today. Today I need cuddles and quiet.')],
 "pt-br": [('Carregada', 'Bora fazer coisas', '🟢 Bateria carregada hoje. Tô bem hoje, bora aproveitar.'), ('Pela metade', 'Funciono, sem extras', '🟡 Bateria pela metade hoje. Tô ok, só sem extras hoje.'), ('Fraca', 'Preciso de ajuda', '🟠 Bateria fraca hoje. Hoje preciso de um pouco de ajuda e carinho.'), ('Zerada', 'Modo sobrevivência', '🔴 Bateria zerada hoje. Hoje preciso de colo e silêncio.')],
 "pt-pt": [('Carregada', 'Bora fazer coisas', '🟢 Bateria carregada hoje. Estou bem hoje, vamos aproveitar.'), ('Pela metade', 'Funciono, sem extras', '🟡 Bateria pela metade hoje. Estou bem, só sem extras hoje.'), ('Fraca', 'Preciso de ajuda', '🟠 Bateria fraca hoje. Hoje preciso de um pouco de ajuda e carinho.'), ('Descarregada', 'Modo sobrevivência', '🔴 Bateria descarregada hoje. Hoje preciso de mimo e silêncio.')],
 "de": [('Voll', 'Bereit für alles', "🟢 Akku heute voll. Mir geht's heute gut, lass uns das nutzen."), ('Halb', 'Ich funktioniere, ohne Extras', "🟡 Akku heute halb. Mir geht's okay, nur heute ohne Extras."), ('Schwach', 'Ich brauche Hilfe', '🟠 Akku heute schwach. Heute brauche ich ein bisschen Hilfe und Zuwendung.'), ('Leer', 'Überlebensmodus', '🔴 Akku heute leer. Heute brauche ich Kuscheln und Ruhe.')],
}
# Who the examples are for: a pet name, never a person's name.
PET = {"en": "Honey", "pt-br": "Amor", "pt-pt": "Amor", "de": "Schatz"}
# The question and answer on the phone in the first panel.
CHAT = {'en': ('How are you today?', "I'm fine."), 'pt-br': ('Tudo bem com você hoje?', 'Tá tudo bem.'), 'pt-pt': ('Está tudo bem hoje?', 'Está tudo bem.'), 'de': ("Wie geht's dir heute?", 'Alles gut.')}
# Full and Empty as worded on the download and 404 pages.
SCENE = {
 "en": {0: ('Fully charged', 'Bring it on'), 3: ('Running on empty', 'Approach with snacks')},
 "pt-br": {0: ('Carregada', 'Pode vir'), 3: ('Zerada', 'Chegue com petiscos')},
 "pt-pt": {0: ('Carregada', 'Venha o que vier'), 3: ('Sem bateria', 'Aproximar com snacks')},
 "de": {0: ('Voll aufgeladen', 'Nur her damit'), 3: ('Leer', 'Nur mit Snacks nähern')},
}
# Message themes as in the app: name, free or Plus, then emoji and message for full, half, low, empty.
THEMES = {
 "en": [
  ('Battery', True, [('🔋', "🟢 Battery full today. I'm good today, let's make the most of it."), ('🔋', "🟡 Battery half today. I'm OK, just no extras today."), ('\U0001faab', '🟠 Battery low today. Today I need a little help and care.'), ('\U0001faab', '🔴 Battery empty today. Today I need cuddles and quiet.')]),
  ('Faces', True, [('😄', "😄 Battery full today. I'm good today, let's make the most of it."), ('🙂', "🙂 Battery half today. I'm OK, just no extras today."), ('😕', '😕 Battery low today. Today I need a little help and care.'), ('😫', '😫 Battery empty today. Today I need cuddles and quiet.')]),
  ('Weather', False, [('☀️', "☀️ Battery full today. I'm good today, let's make the most of it."), ('⛅', "⛅ Battery half today. I'm OK, just no extras today."), ('🌧️', '🌧️ Battery low today. Today I need a little help and care.'), ('⛈️', '⛈️ Battery empty today. Today I need cuddles and quiet.')]),
  ('Animals', False, [('🐆', "🐆 Battery full today. I'm good today, let's make the most of it."), ('🐈', "🐈 Battery half today. I'm OK, just no extras today."), ('🐢', '🐢 Battery low today. Today I need a little help and care.'), ('🦥', '🦥 Battery empty today. Today I need cuddles and quiet.')]),
 ],
 "pt-br": [
  ('Bateria', True, [('🔋', '🟢 Bateria carregada hoje. Tô bem hoje, bora aproveitar.'), ('🔋', '🟡 Bateria pela metade hoje. Tô ok, só sem extras hoje.'), ('\U0001faab', '🟠 Bateria fraca hoje. Hoje preciso de um pouco de ajuda e carinho.'), ('\U0001faab', '🔴 Bateria zerada hoje. Hoje preciso de colo e silêncio.')]),
  ('Carinhas', True, [('😄', '😄 Bateria carregada hoje. Tô bem hoje, bora aproveitar.'), ('🙂', '🙂 Bateria pela metade hoje. Tô ok, só sem extras hoje.'), ('😕', '😕 Bateria fraca hoje. Hoje preciso de um pouco de ajuda e carinho.'), ('😫', '😫 Bateria zerada hoje. Hoje preciso de colo e silêncio.')]),
  ('Clima', False, [('☀️', '☀️ Bateria carregada hoje. Tô bem hoje, bora aproveitar.'), ('⛅', '⛅ Bateria pela metade hoje. Tô ok, só sem extras hoje.'), ('🌧️', '🌧️ Bateria fraca hoje. Hoje preciso de um pouco de ajuda e carinho.'), ('⛈️', '⛈️ Bateria zerada hoje. Hoje preciso de colo e silêncio.')]),
  ('Bichos', False, [('🐆', '🐆 Bateria carregada hoje. Tô bem hoje, bora aproveitar.'), ('🐈', '🐈 Bateria pela metade hoje. Tô ok, só sem extras hoje.'), ('🐢', '🐢 Bateria fraca hoje. Hoje preciso de um pouco de ajuda e carinho.'), ('🦥', '🦥 Bateria zerada hoje. Hoje preciso de colo e silêncio.')]),
 ],
 "pt-pt": [
  ('Bateria', True, [('🔋', '🟢 Bateria carregada hoje. Estou bem hoje, vamos aproveitar.'), ('🔋', '🟡 Bateria pela metade hoje. Estou bem, só sem extras hoje.'), ('\U0001faab', '🟠 Bateria fraca hoje. Hoje preciso de um pouco de ajuda e carinho.'), ('\U0001faab', '🔴 Bateria descarregada hoje. Hoje preciso de mimo e silêncio.')]),
  ('Carinhas', True, [('😄', '😄 Bateria carregada hoje. Estou bem hoje, vamos aproveitar.'), ('🙂', '🙂 Bateria pela metade hoje. Estou bem, só sem extras hoje.'), ('😕', '😕 Bateria fraca hoje. Hoje preciso de um pouco de ajuda e carinho.'), ('😫', '😫 Bateria descarregada hoje. Hoje preciso de mimo e silêncio.')]),
  ('Tempo', False, [('☀️', '☀️ Bateria carregada hoje. Estou bem hoje, vamos aproveitar.'), ('⛅', '⛅ Bateria pela metade hoje. Estou bem, só sem extras hoje.'), ('🌧️', '🌧️ Bateria fraca hoje. Hoje preciso de um pouco de ajuda e carinho.'), ('⛈️', '⛈️ Bateria descarregada hoje. Hoje preciso de mimo e silêncio.')]),
  ('Animais', False, [('🐆', '🐆 Bateria carregada hoje. Estou bem hoje, vamos aproveitar.'), ('🐈', '🐈 Bateria pela metade hoje. Estou bem, só sem extras hoje.'), ('🐢', '🐢 Bateria fraca hoje. Hoje preciso de um pouco de ajuda e carinho.'), ('🦥', '🦥 Bateria descarregada hoje. Hoje preciso de mimo e silêncio.')]),
 ],
 "de": [
  ('Akku', True, [('🔋', "🟢 Akku heute voll. Mir geht's heute gut, lass uns das nutzen."), ('🔋', "🟡 Akku heute halb. Mir geht's okay, nur heute ohne Extras."), ('\U0001faab', '🟠 Akku heute schwach. Heute brauche ich ein bisschen Hilfe und Zuwendung.'), ('\U0001faab', '🔴 Akku heute leer. Heute brauche ich Kuscheln und Ruhe.')]),
  ('Gesichter', True, [('😄', "😄 Akku heute voll. Mir geht's heute gut, lass uns das nutzen."), ('🙂', "🙂 Akku heute halb. Mir geht's okay, nur heute ohne Extras."), ('😕', '😕 Akku heute schwach. Heute brauche ich ein bisschen Hilfe und Zuwendung.'), ('😫', '😫 Akku heute leer. Heute brauche ich Kuscheln und Ruhe.')]),
  ('Wetter', False, [('☀️', "☀️ Akku heute voll. Mir geht's heute gut, lass uns das nutzen."), ('⛅', "⛅ Akku heute halb. Mir geht's okay, nur heute ohne Extras."), ('🌧️', '🌧️ Akku heute schwach. Heute brauche ich ein bisschen Hilfe und Zuwendung.'), ('⛈️', '⛈️ Akku heute leer. Heute brauche ich Kuscheln und Ruhe.')]),
  ('Tiere', False, [('🐆', "🐆 Akku heute voll. Mir geht's heute gut, lass uns das nutzen."), ('🐈', "🐈 Akku heute halb. Mir geht's okay, nur heute ohne Extras."), ('🐢', '🐢 Akku heute schwach. Heute brauche ich ein bisschen Hilfe und Zuwendung.'), ('🦥', '🦥 Akku heute leer. Heute brauche ich Kuscheln und Ruhe.')]),
 ],
}
# Plus: her own theme, one emoji per level. The emojis are only an example; the app starts with empty fields.
OWN = {"en": "Your own theme", "pt-br": "Seu próprio tema", "pt-pt": "O seu próprio tema", "de": "Dein eigenes Thema"}
for _c, _n in OWN.items():
    THEMES[_c].append((_n, False, [(e, e + m[m.index(" "):]) for e, (_, m) in zip(("🚀", "☕", "🧦", "🛌"), THEMES[_c][0][2])]))
# Plus launch price as shown on Google Play (January 2027). Change it here when the price changes in the store.
PRICE = {"en": ("€1.99", "Launch price, paid once. <span>€4.99 after the launch</span>"), "pt-br": ("R$ 7,99", "Preço de lançamento, uma vez só. <span>R$\u00a014,90 após o lançamento</span>"),
         "pt-pt": ("1,99 €", "Preço de lançamento, uma só vez. <span>4,99\u00a0€ após o lançamento</span>"), "de": ("1,99 €", "Startpreis, einmalig. <span>4,99\u00a0€ nach dem Start</span>")}
for _c, (_p, _n) in PRICE.items():
    _p = _p.replace(" ", "\u00a0")
    N[_c].update(price=_p, price_note=_n, diff_rows=[tuple(x.replace("{price}", _p) for x in row) for row in N[_c]["diff_rows"]])
for _c in N: T[_c].update(N[_c])

KW = {
 "en": dict(levels_h2="energy", steps_h2="One tap.", styles_h2="Your tone.", langs_h2="Theirs too.", priv_h2="on your phone."),
 "pt-br": dict(levels_h2="energia", steps_h2="Um toque.", styles_h2="No seu tom.", langs_h2="E o deles.", priv_h2="no seu celular."),
 "pt-pt": dict(levels_h2="energia", steps_h2="Um toque.", styles_h2="No seu tom.", langs_h2="E a deles.", priv_h2="no seu telemóvel."),
 "de": dict(levels_h2="Energie", steps_h2="Ein Tipp.", styles_h2="Dein Ton.", langs_h2="Und ihre.", priv_h2="auf deinem Handy."),
}

# Animation at the top of the home page. Frames: real app screens (assets/img/demo-<language>-1..7.webp).
# spots: where the finger taps in each frame, in % of the screen. msg: the message exactly as the app writes it.
DEMO = {
 "en": dict(done='Fair warning given.', pause='Pause animation', play='Play animation',
   alt="How Beware of Me works: pick your battery level, add a reason, send it. The other person gets one picture with your battery and your message.",
   spots=[[42.0, 28.7], [31.2, 77.2], [14.1, 28.3], [49.0, 57.9], [50.0, 94.8], [50.0, 84.5], [50.0, 81.8]], card_h=617),
 "pt-br": dict(done='Aviso dado.', pause='Pausar animação', play='Reproduzir animação',
   alt='Como o Beware of Me funciona: escolha o nível da bateria, acrescente um motivo e envie. A outra pessoa recebe uma imagem com a sua bateria e a sua mensagem.',
   spots=[[42.0, 33.4], [31.9, 77.2], [13.7, 28.3], [49.0, 57.9], [50.0, 94.8], [50.0, 84.5], [50.0, 84.4]], card_h=617),
 "pt-pt": dict(done='Aviso dado.', pause='Pausar animação', play='Reproduzir animação',
   alt='Como funciona o Beware of Me: escolha o nível da bateria, junte um motivo e envie. A outra pessoa recebe uma imagem com a sua bateria e a sua mensagem.',
   spots=[[42.0, 28.7], [31.9, 77.2], [13.7, 28.3], [49.0, 57.9], [50.0, 94.8], [50.0, 84.5], [50.0, 84.4]], card_h=656),
 "de": dict(done='Fair gewarnt.', pause='Animation anhalten', play='Animation abspielen',
   alt='So funktioniert Beware of Me: Akkustand wählen, Grund hinzufügen, senden. Die andere Person bekommt ein Bild mit deinem Akku und deiner Nachricht.',
   spots=[[42.0, 33.4], [32.5, 77.2], [14.6, 28.3], [49.0, 59.4], [50.0, 94.8], [50.0, 84.5], [50.0, 88.8]], card_h=656),
}
