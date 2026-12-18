# -*- coding: utf-8 -*-
# Privacy policy text, same structure and voice as the Onevex and Bullsheet Bingo policies.
# Placeholders: {ctrl} = controller block (HTML), {email} = support email.

def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


PR = {}

# ------------------------------------------------------------------ English
PR["en"] = dict(
    updated_label="Last updated", updated="December 17, 2026",
    sections=[
        ("General", f"""<p>1.1. We, The Dino Labs LLC, operator of Beware of Me (the “Company”), process personal data when you use the Beware of Me apps for Android and iOS and our website bewareofme.app (together, the “Services”). We handle your personal data confidentially and in accordance with applicable data protection laws.</p>
<p>1.2. This Privacy Policy explains the nature, scope and purpose of the processing of personal data in connection with the Services. We apply the same privacy standards to all users regardless of where they are located.</p>
<p>1.3. The controller for the processing of personal data is:</p>
{{ctrl}}
<p>1.4. Where applicable law requires it, we may designate a local representative to act on our behalf in data protection matters.</p>"""),
        ("Data We Process", f"""<p>2.1. No account required: You can use Beware of Me without registering. We do not ask for your name, email address or any other profile data to use the Services.</p>
<p>2.2. Data stored on your device: Everything you enter in the app is saved only on your phone, including the name you enter, your energy levels, reasons, requests and notes, the people you send messages to, your cycle and life-stage settings, your language and message style settings, and whether Plus is unlocked. Beware of Me has no backend and no analytics, so this data is not sent to us and we have no access to it.</p>
<p>2.3. Health-related data: Cycle and life-stage settings (such as PMS, period, perimenopause or menopause) may constitute health-related data under applicable law. This data stays on your phone. We do not receive or process it, and it is never shared with us or third parties.</p>
<p>2.4. Calendar: If you allow it, the app reads the calendar on your phone to show the day's events on the main screen. Your calendar is read only on your device and is never sent to us or anyone else. You can refuse or withdraw this permission at any time in your phone's settings.</p>
<p>2.5. Purchases: Plus is a one-time purchase made through Google Play or the App Store. Google or Apple process the payment and your payment details as independent controllers under their own privacy policies. The app only receives confirmation from the store that Plus was bought and when, to unlock Plus on your phone. Google and Apple provide us with the transaction information we need for accounting, tax and refunds, such as order number, date, product, price and country.</p>
<p>2.6. Website access data: When you visit our website, the hosting provider automatically processes technical data transmitted by your browser, which may include:</p>
{ul(["IP address", "Date and time of access", "Requested pages and files", "Browser type, version and language settings", "Device type and operating system"])}
<p>This data is necessary to deliver the website and to ensure its stability and security.</p>
<p>2.7. Communications: If you contact us, we process the information you provide in that communication.</p>"""),
        ("Purpose and Legal Basis of Processing", f"""<p>3.1. We process personal data for the following purposes:</p>
{ul(["Delivering the website", "Ensuring the security and stability of the Services", "Handling purchases of Plus, including accounting, tax and refunds", "Answering your requests when you contact us", "Complying with legal obligations"])}
<p>3.2. We process personal data only where the law allows it, in particular because it is necessary:</p>
{ul(["to provide the Services you use, including Plus (performance of a contract)", "for our legitimate interest in keeping the Services secure and stable and answering inquiries", "to comply with legal obligations, for example accounting and tax rules"])}
<p>Where the GDPR applies, these are Art. 6(1)(b), (f) and (c) GDPR. Where the LGPD applies, these are Art. 7, V, IX and II LGPD.</p>"""),
        ("Hosting and Infrastructure", """<p>The app does not use any servers of ours: it works entirely on your phone.</p>
<p>The website is hosted by an external hosting provider, which provides the infrastructure needed to operate the website and processes the website access data described in section 2.6 on our behalf.</p>
<p>All fonts, images and files of the website are delivered from our own hosting. We do not load fonts or scripts from Google or other content delivery networks.</p>
<p>Legal basis: our legitimate interest in a secure and reliable website.</p>"""),
        ("Cookies and Local Storage", """<p>5.1. Our website does not use cookies and does not store anything on your device.</p>
<p>5.2. The app stores your data on your phone (section 2.2). This is strictly necessary to provide the app you requested, so no consent is required.</p>
<p>5.3. You can export, import or delete your app data at any time in the app's Settings. Uninstalling the app also deletes it.</p>"""),
        ("Analytics", """<p>We do not use analytics, tracking or advertising tools in the app or on the website. We do not collect usage statistics, and we do not create user profiles.</p>"""),
        ("Third-Party Apps and Services", """<p>When you send a message, the app opens your phone's share options with the text ready, for example WhatsApp, Telegram, Signal, SMS, email or Stories. The app you choose sends the message under its own terms and privacy policy. We never see your messages or who you send them to.</p>
<p>If you use your phone's own backup (for example Google or iCloud backup), your phone may include app data in that backup. That backup is handled by Google or Apple under their own terms.</p>
<p>Third-party services are governed by their own terms and privacy policies, and the Company is not responsible for their data practices.</p>"""),
        ("Data Sharing and International Transfers", f"""<p>8.1. We share personal data with third parties only when necessary:</p>
{ul(["Service providers (website hosting) acting as data processors under our instructions", "Google and Apple, to process purchases of Plus", "Legal authorities when required to comply with legal obligations or court orders"])}
<p>We do not sell your personal data, and we do not share it with advertisers or data brokers.</p>
<p>8.2. The Dino Labs LLC is based in the USA. Where personal data is transferred to countries outside the EU/EEA or Brazil, we only do so with the safeguards required by applicable law, such as adequacy decisions or standard contractual clauses.</p>"""),
        ("Data Retention and Security", """<p>9.1. Retention: Website access data is kept by the hosting provider only as long as needed to deliver the website and investigate security incidents, and is then deleted. Transaction information for purchases is kept as long as accounting and tax law requires. Messages you send us are deleted once your request is resolved, unless legal retention obligations apply.</p>
<p>9.2. App data stays on your phone until you delete it in Settings or uninstall the app.</p>
<p>9.3. Security: We implement appropriate technical and organizational measures to protect personal data against unauthorized access, loss, destruction or alteration.</p>"""),
        ("Your Privacy Rights", f"""<p>10.1. Depending on the law that applies to you (for example the GDPR in the EU or the LGPD in Brazil), you have the right to:</p>
{ul(["access your personal data and receive a copy", "have inaccurate or incomplete data corrected", "have your data deleted", "restrict or object to certain processing", "receive your data in a portable format", "withdraw consent at any time, without affecting prior processing"])}
<p>10.2. How to exercise your rights: Contact us at <a href="mailto:{{email}}">{{email}}</a>. We will respond within the time required by applicable law, normally within 30 days. Because your app data is stored only on your phone, we cannot access, correct or delete it for you; you can do this yourself in the app's Settings.</p>
<p>10.3. Right to lodge a complaint: You have the right to lodge a complaint with the data protection authority in your country of residence.</p>"""),
        ("Children’s Privacy", """<p>The Services are intended for users who are 16 years of age or older. We do not knowingly collect personal data from children under 16. If you believe a child has provided us with personal data, please contact us at <a href="mailto:{email}">{email}</a>.</p>"""),
        ("Not Medical Advice", """<p>Beware of Me is not a medical app. It does not diagnose, treat or predict any condition.</p>"""),
        ("Changes to This Privacy Policy", """<p>We may update this Privacy Policy to reflect changes in the Services, our practices or legal requirements. If the app changes how it handles data, for example if optional accounts are added, we will update this policy before the change is released. The current version is always available at bewareofme.app/privacy.</p>"""),
    ],
)

# ------------------------------------------------------------------ Português (Brasil)
PR["pt-br"] = dict(
    updated_label="Última atualização", updated="17 de dezembro de 2026",
    sections=[
        ("Disposições gerais", f"""<p>1.1. Nós, a The Dino Labs LLC, operadora do Beware of Me (a “Empresa”), tratamos dados pessoais quando você usa os apps Beware of Me para Android e iOS e o nosso site bewareofme.app (em conjunto, os “Serviços”). Tratamos seus dados pessoais com confidencialidade e de acordo com as leis de proteção de dados aplicáveis.</p>
<p>1.2. Esta Política de Privacidade explica a natureza, o alcance e a finalidade do tratamento de dados pessoais relacionado aos Serviços. Aplicamos os mesmos padrões de privacidade a todos os usuários, onde quer que estejam.</p>
<p>1.3. O controlador responsável pelo tratamento de dados pessoais é:</p>
{{ctrl}}
<p>1.4. Quando a lei aplicável exigir, poderemos designar um representante local para atuar em nosso nome em questões de proteção de dados.</p>"""),
        ("Dados que tratamos", f"""<p>2.1. Sem conta: Você pode usar o Beware of Me sem se cadastrar. Não pedimos seu nome, e-mail nem qualquer outro dado de perfil para usar os Serviços.</p>
<p>2.2. Dados guardados no seu aparelho: Tudo o que você registra no app fica salvo só no seu celular, incluindo o nome que você informa, seus níveis de energia, motivos, pedidos e anotações, as pessoas para quem você envia mensagens, as configurações de ciclo e fase da vida, as configurações de idioma e estilo das mensagens e se o Plus está liberado. O Beware of Me não tem servidor nem estatísticas, então esses dados não são enviados para nós e não temos acesso a eles.</p>
<p>2.3. Dados de saúde: As configurações de ciclo e fase da vida (como TPM, menstruação, perimenopausa ou menopausa) podem ser consideradas dados sensíveis referentes à saúde pela lei aplicável. Esses dados ficam no seu celular. Não os recebemos nem tratamos, e eles nunca são compartilhados conosco nem com terceiros.</p>
<p>2.4. Calendário: Se você permitir, o app lê o calendário do seu celular para mostrar os compromissos do dia na tela principal. O calendário é lido apenas no seu aparelho e nunca é enviado para nós nem para ninguém. Você pode recusar ou retirar essa permissão a qualquer momento nas configurações do celular.</p>
<p>2.5. Compras: O Plus é uma compra única feita pelo Google Play ou pela App Store. O Google ou a Apple processam o pagamento e seus dados de pagamento como controladores independentes, conforme as políticas de privacidade deles. O app só recebe da loja a confirmação de que o Plus foi comprado e quando, para liberá-lo no seu celular. O Google e a Apple nos fornecem as informações da transação necessárias para contabilidade, impostos e reembolsos, como número do pedido, data, produto, preço e país.</p>
<p>2.6. Dados de acesso ao site: Quando você visita nosso site, o provedor de hospedagem trata automaticamente dados técnicos enviados pelo seu navegador, que podem incluir:</p>
{ul(["Endereço IP", "Data e hora do acesso", "Páginas e arquivos solicitados", "Tipo, versão e idioma do navegador", "Tipo de aparelho e sistema operacional"])}
<p>Esses dados são necessários para entregar o site e garantir sua estabilidade e segurança.</p>
<p>2.7. Comunicações: Se você entrar em contato conosco, tratamos as informações que você enviar nessa comunicação.</p>"""),
        ("Finalidade e base legal do tratamento", f"""<p>3.1. Tratamos dados pessoais para as seguintes finalidades:</p>
{ul(["Entregar o site", "Garantir a segurança e a estabilidade dos Serviços", "Processar compras do Plus, incluindo contabilidade, impostos e reembolsos", "Responder às suas solicitações quando você entra em contato", "Cumprir obrigações legais"])}
<p>3.2. Só tratamos dados pessoais quando a lei permite, em especial porque o tratamento é necessário:</p>
{ul(["para fornecer os Serviços que você usa, incluindo o Plus (execução de contrato)", "para nosso legítimo interesse em manter os Serviços seguros e estáveis e responder a solicitações", "para cumprir obrigações legais, por exemplo regras contábeis e fiscais"])}
<p>Quando a LGPD se aplica, essas bases são as do art. 7º, V, IX e II, da LGPD. Quando o RGPD se aplica, são as do art. 6º(1)(b), (f) e (c) do RGPD.</p>"""),
        ("Hospedagem e infraestrutura", """<p>O app não usa nenhum servidor nosso: ele funciona inteiramente no seu celular.</p>
<p>O site é hospedado por um provedor de hospedagem externo, que fornece a infraestrutura necessária para operar o site e trata, em nosso nome, os dados de acesso descritos na seção 2.6.</p>
<p>Todas as fontes, imagens e arquivos do site são entregues pela nossa própria hospedagem. Não carregamos fontes nem scripts do Google ou de outras redes de distribuição de conteúdo.</p>
<p>Base legal: nosso legítimo interesse em um site seguro e confiável.</p>"""),
        ("Cookies e armazenamento local", """<p>5.1. Nosso site não usa cookies e não guarda nada no seu aparelho.</p>
<p>5.2. O app guarda seus dados no seu celular (seção 2.2). Isso é estritamente necessário para fornecer o app que você pediu, por isso não é preciso consentimento.</p>
<p>5.3. Você pode exportar, importar ou apagar os dados do app a qualquer momento nas Configurações do app. Desinstalar o app também apaga esses dados.</p>"""),
        ("Estatísticas", """<p>Não usamos ferramentas de estatística, rastreamento ou publicidade no app nem no site. Não coletamos estatísticas de uso e não criamos perfis de usuários.</p>"""),
        ("Apps e serviços de terceiros", """<p>Quando você envia uma mensagem, o app abre as opções de compartilhamento do celular com o texto pronto, por exemplo WhatsApp, Telegram, Signal, SMS, e-mail ou stories. O app que você escolher envia a mensagem conforme os termos e a política de privacidade dele. Nunca vemos suas mensagens nem para quem você as envia.</p>
<p>Se você usa o backup do próprio celular (por exemplo, backup do Google ou do iCloud), o celular pode incluir os dados do app nesse backup. Esse backup é tratado pelo Google ou pela Apple, conforme os termos deles.</p>
<p>Serviços de terceiros seguem seus próprios termos e políticas de privacidade, e a Empresa não é responsável pelas práticas de dados deles.</p>"""),
        ("Compartilhamento de dados e transferências internacionais", f"""<p>8.1. Só compartilhamos dados pessoais com terceiros quando necessário:</p>
{ul(["Prestadores de serviço (hospedagem do site) que atuam como operadores, conforme nossas instruções", "Google e Apple, para processar compras do Plus", "Autoridades, quando exigido para cumprir obrigações legais ou ordens judiciais"])}
<p>Não vendemos seus dados pessoais e não os compartilhamos com anunciantes nem corretores de dados.</p>
<p>8.2. A The Dino Labs LLC tem sede nos EUA. Quando dados pessoais são transferidos para fora do Brasil ou da UE/EEE, isso só acontece com as garantias exigidas pela lei aplicável, como decisões de adequação ou cláusulas contratuais padrão.</p>"""),
        ("Retenção e segurança dos dados", """<p>9.1. Retenção: Os dados de acesso ao site são mantidos pelo provedor de hospedagem apenas pelo tempo necessário para entregar o site e investigar incidentes de segurança, e depois são apagados. As informações de transação das compras são mantidas pelo prazo exigido pela legislação contábil e fiscal. As mensagens que você nos envia são apagadas quando sua solicitação é resolvida, salvo obrigação legal de guarda.</p>
<p>9.2. Os dados do app ficam no seu celular até você apagá-los nas Configurações ou desinstalar o app.</p>
<p>9.3. Segurança: Adotamos medidas técnicas e organizacionais adequadas para proteger os dados pessoais contra acesso não autorizado, perda, destruição ou alteração.</p>"""),
        ("Seus direitos", f"""<p>10.1. Conforme a lei aplicável a você (por exemplo, a LGPD no Brasil ou o RGPD na UE), você tem direito a:</p>
{ul(["confirmar se tratamos seus dados e acessá-los", "corrigir dados incompletos, inexatos ou desatualizados", "pedir a eliminação dos seus dados", "limitar ou se opor a determinados tratamentos", "receber seus dados em formato portável", "saber com quem compartilhamos seus dados", "revogar o consentimento a qualquer momento, sem afetar o tratamento anterior"])}
<p>10.2. Como exercer seus direitos: Escreva para <a href="mailto:{{email}}">{{email}}</a>. Responderemos no prazo exigido pela lei aplicável. Como os dados do app ficam só no seu celular, não conseguimos acessá-los, corrigi-los ou apagá-los por você, mas você pode fazer isso nas Configurações do app.</p>
<p>10.3. Direito de reclamação: Você tem o direito de apresentar reclamação à autoridade de proteção de dados do seu país de residência (no Brasil, a ANPD).</p>"""),
        ("Privacidade de crianças e adolescentes", """<p>Os Serviços são destinados a pessoas a partir de 16 anos. Não coletamos conscientemente dados pessoais de menores de 16 anos. Se você acredita que uma criança nos forneceu dados pessoais, escreva para <a href="mailto:{email}">{email}</a>.</p>"""),
        ("Não é aconselhamento médico", """<p>O Beware of Me não é um app médico. Ele não diagnostica, não trata e não prevê nenhuma condição.</p>"""),
        ("Alterações desta Política de Privacidade", """<p>Podemos atualizar esta Política de Privacidade para refletir mudanças nos Serviços, nas nossas práticas ou na legislação. Se o app mudar a forma de tratar dados, por exemplo se forem adicionadas contas opcionais, atualizaremos esta política antes de a mudança ser lançada. A versão atual está sempre disponível em bewareofme.app/pt-br/privacy.</p>"""),
    ],
)

# ------------------------------------------------------------------ Português (Portugal)
PR["pt-pt"] = dict(
    updated_label="Última atualização", updated="17 de dezembro de 2026",
    sections=[
        ("Disposições gerais", f"""<p>1.1. Nós, a The Dino Labs LLC, operadora do Beware of Me (a “Empresa”), tratamos dados pessoais quando utiliza as apps Beware of Me para Android e iOS e o nosso site bewareofme.app (em conjunto, os “Serviços”). Tratamos os seus dados pessoais com confidencialidade e de acordo com a legislação de proteção de dados aplicável.</p>
<p>1.2. Esta Política de Privacidade explica a natureza, o âmbito e a finalidade do tratamento de dados pessoais relacionado com os Serviços. Aplicamos os mesmos padrões de privacidade a todos os utilizadores, onde quer que se encontrem.</p>
<p>1.3. O responsável pelo tratamento de dados pessoais é:</p>
{{ctrl}}
<p>1.4. Quando a lei aplicável o exigir, poderemos designar um representante local para atuar em nosso nome em matérias de proteção de dados.</p>"""),
        ("Dados que tratamos", f"""<p>2.1. Sem conta: Pode usar o Beware of Me sem se registar. Não pedimos o seu nome, e-mail nem quaisquer outros dados de perfil para utilizar os Serviços.</p>
<p>2.2. Dados guardados no seu dispositivo: Tudo o que regista na app fica guardado apenas no seu telemóvel, incluindo o nome que indica, os seus níveis de energia, motivos, pedidos e notas, as pessoas a quem envia mensagens, as definições de ciclo e fase da vida, as definições de idioma e estilo das mensagens e se o Plus está desbloqueado. O Beware of Me não tem servidor nem estatísticas, por isso estes dados não nos são enviados e não temos acesso a eles.</p>
<p>2.3. Dados relativos à saúde: As definições de ciclo e fase da vida (como TPM, menstruação, perimenopausa ou menopausa) podem constituir dados relativos à saúde nos termos da lei aplicável. Estes dados ficam no seu telemóvel. Não os recebemos nem tratamos, e nunca são partilhados connosco nem com terceiros.</p>
<p>2.4. Calendário: Se o permitir, a app lê o calendário do seu telemóvel para mostrar os compromissos do dia no ecrã principal. O calendário é lido apenas no seu dispositivo e nunca é enviado para nós nem para ninguém. Pode recusar ou retirar esta permissão a qualquer momento nas definições do telemóvel.</p>
<p>2.5. Compras: O Plus é uma compra única feita no Google Play ou na App Store. A Google ou a Apple processam o pagamento e os seus dados de pagamento como responsáveis independentes, segundo as respetivas políticas de privacidade. A app só recebe da loja a confirmação de que o Plus foi comprado e quando, para o desbloquear no seu telemóvel. A Google e a Apple fornecem-nos a informação da transação necessária para contabilidade, impostos e reembolsos, como número da encomenda, data, produto, preço e país.</p>
<p>2.6. Dados de acesso ao site: Quando visita o nosso site, o fornecedor de alojamento trata automaticamente dados técnicos enviados pelo seu navegador, que podem incluir:</p>
{ul(["Endereço IP", "Data e hora do acesso", "Páginas e ficheiros pedidos", "Tipo, versão e idioma do navegador", "Tipo de dispositivo e sistema operativo"])}
<p>Estes dados são necessários para disponibilizar o site e garantir a sua estabilidade e segurança.</p>
<p>2.7. Comunicações: Se nos contactar, tratamos a informação que nos enviar nessa comunicação.</p>"""),
        ("Finalidade e fundamento jurídico do tratamento", f"""<p>3.1. Tratamos dados pessoais para as seguintes finalidades:</p>
{ul(["Disponibilizar o site", "Garantir a segurança e a estabilidade dos Serviços", "Processar compras do Plus, incluindo contabilidade, impostos e reembolsos", "Responder aos seus pedidos quando nos contacta", "Cumprir obrigações legais"])}
<p>3.2. Só tratamos dados pessoais quando a lei o permite, em especial porque o tratamento é necessário:</p>
{ul(["para prestar os Serviços que utiliza, incluindo o Plus (execução de um contrato)", "para os nossos interesses legítimos em manter os Serviços seguros e estáveis e responder a pedidos", "para cumprir obrigações legais, por exemplo regras contabilísticas e fiscais"])}
<p>Quando se aplica o RGPD, estes fundamentos correspondem ao art. 6.º, n.º 1, alíneas b), f) e c), do RGPD. Quando se aplica a LGPD, correspondem ao art. 7.º, V, IX e II, da LGPD.</p>"""),
        ("Alojamento e infraestrutura", """<p>A app não usa nenhum servidor nosso: funciona inteiramente no seu telemóvel.</p>
<p>O site é alojado por um fornecedor de alojamento externo, que disponibiliza a infraestrutura necessária para o site e trata, por nossa conta, os dados de acesso descritos na secção 2.6.</p>
<p>Todos os tipos de letra, imagens e ficheiros do site são servidos a partir do nosso próprio alojamento. Não carregamos tipos de letra nem scripts da Google ou de outras redes de distribuição de conteúdos.</p>
<p>Fundamento jurídico: o nosso interesse legítimo num site seguro e fiável.</p>"""),
        ("Cookies e armazenamento local", """<p>5.1. O nosso site não usa cookies e não guarda nada no seu dispositivo.</p>
<p>5.2. A app guarda os seus dados no seu telemóvel (secção 2.2). Isto é estritamente necessário para prestar a app que pediu, pelo que não é necessário consentimento.</p>
<p>5.3. Pode exportar, importar ou apagar os dados da app a qualquer momento nas Definições da app. Desinstalar a app também os apaga.</p>"""),
        ("Estatísticas", """<p>Não usamos ferramentas de estatística, rastreamento ou publicidade na app nem no site. Não recolhemos estatísticas de utilização nem criamos perfis de utilizadores.</p>"""),
        ("Apps e serviços de terceiros", """<p>Quando envia uma mensagem, a app abre as opções de partilha do telemóvel com o texto pronto, por exemplo WhatsApp, Telegram, Signal, SMS, e-mail ou stories. A app que escolher envia a mensagem segundo os seus próprios termos e política de privacidade. Nunca vemos as suas mensagens nem a quem as envia.</p>
<p>Se usar a cópia de segurança do próprio telemóvel (por exemplo, da Google ou do iCloud), o telemóvel pode incluir os dados da app nessa cópia. Essa cópia é tratada pela Google ou pela Apple, segundo os termos delas.</p>
<p>Os serviços de terceiros regem-se pelos seus próprios termos e políticas de privacidade, e a Empresa não é responsável pelas práticas de dados desses serviços.</p>"""),
        ("Partilha de dados e transferências internacionais", f"""<p>8.1. Só partilhamos dados pessoais com terceiros quando necessário:</p>
{ul(["Prestadores de serviços (alojamento do site) que atuam como subcontratantes, segundo as nossas instruções", "Google e Apple, para processar compras do Plus", "Autoridades, quando exigido para cumprir obrigações legais ou decisões judiciais"])}
<p>Não vendemos os seus dados pessoais e não os partilhamos com anunciantes nem intermediários de dados.</p>
<p>8.2. A The Dino Labs LLC tem sede nos EUA. Quando há transferência de dados pessoais para fora da UE/EEE ou do Brasil, isso só acontece com as garantias exigidas pela lei aplicável, como decisões de adequação ou cláusulas contratuais-tipo.</p>"""),
        ("Conservação e segurança dos dados", """<p>9.1. Conservação: Os dados de acesso ao site são conservados pelo fornecedor de alojamento apenas pelo tempo necessário para disponibilizar o site e investigar incidentes de segurança, sendo depois apagados. A informação das transações de compra é conservada pelo prazo exigido pela legislação contabilística e fiscal. As mensagens que nos envia são apagadas quando o seu pedido estiver resolvido, salvo obrigação legal de conservação.</p>
<p>9.2. Os dados da app ficam no seu telemóvel até os apagar nas Definições ou desinstalar a app.</p>
<p>9.3. Segurança: Aplicamos medidas técnicas e organizativas adequadas para proteger os dados pessoais contra acesso não autorizado, perda, destruição ou alteração.</p>"""),
        ("Os seus direitos", f"""<p>10.1. Consoante a lei que lhe for aplicável (por exemplo, o RGPD na UE ou a LGPD no Brasil), tem direito a:</p>
{ul(["aceder aos seus dados pessoais e obter uma cópia", "retificar dados inexatos ou incompletos", "apagar os seus dados", "limitar ou opor-se a determinados tratamentos", "receber os seus dados num formato portável", "retirar o consentimento a qualquer momento, sem afetar o tratamento anterior"])}
<p>10.2. Como exercer os seus direitos: Contacte-nos através de <a href="mailto:{{email}}">{{email}}</a>. Responderemos no prazo exigido pela lei aplicável, normalmente em 30 dias. Como os dados da app ficam apenas no seu telemóvel, não os podemos consultar, corrigir ou apagar por si; pode fazê-lo nas Definições da app.</p>
<p>10.3. Direito de apresentar reclamação: Tem o direito de apresentar reclamação à autoridade de proteção de dados do seu país de residência (em Portugal, a CNPD).</p>"""),
        ("Privacidade de crianças", """<p>Os Serviços destinam-se a pessoas a partir dos 16 anos. Não recolhemos intencionalmente dados pessoais de menores de 16 anos. Se considerar que uma criança nos forneceu dados pessoais, contacte-nos através de <a href="mailto:{email}">{email}</a>.</p>"""),
        ("Não é aconselhamento médico", """<p>O Beware of Me não é uma app médica. Não diagnostica, não trata e não prevê qualquer condição.</p>"""),
        ("Alterações a esta Política de Privacidade", """<p>Podemos atualizar esta Política de Privacidade para refletir alterações nos Serviços, nas nossas práticas ou na legislação. Se a app mudar a forma como trata dados, por exemplo se forem acrescentadas contas opcionais, atualizaremos esta política antes de a alteração ser lançada. A versão atual está sempre disponível em bewareofme.app/pt-pt/privacy.</p>"""),
    ],
)

# ------------------------------------------------------------------ Deutsch
PR["de"] = dict(
    updated_label="Stand", updated="17. Dezember 2026",
    sections=[
        ("Allgemeines", f"""<p>1.1. Wir, The Dino Labs LLC, Betreiberin von Beware of Me (das „Unternehmen“), verarbeiten personenbezogene Daten, wenn du die Beware of Me Apps für Android und iOS und unsere Website bewareofme.app nutzt (zusammen die „Dienste“). Wir behandeln deine personenbezogenen Daten vertraulich und entsprechend den geltenden Datenschutzgesetzen.</p>
<p>1.2. Diese Datenschutzerklärung erläutert Art, Umfang und Zweck der Verarbeitung personenbezogener Daten im Zusammenhang mit den Diensten. Wir wenden für alle Nutzerinnen und Nutzer dieselben Datenschutzstandards an, unabhängig davon, wo sie sich befinden.</p>
<p>1.3. Verantwortlich für die Verarbeitung personenbezogener Daten ist:</p>
{{ctrl}}
<p>1.4. Soweit das anwendbare Recht es verlangt, können wir einen örtlichen Vertreter benennen, der in Datenschutzfragen in unserem Namen handelt.</p>"""),
        ("Welche Daten wir verarbeiten", f"""<p>2.1. Kein Konto nötig: Du kannst Beware of Me ohne Registrierung nutzen. Wir fragen weder nach deinem Namen noch nach deiner E-Mail-Adresse oder anderen Profildaten.</p>
<p>2.2. Daten auf deinem Gerät: Alles, was du in der App eingibst, wird nur auf deinem Handy gespeichert, darunter der Name, den du angibst, deine Energielevel, Gründe, Bitten und Notizen, die Personen, an die du Nachrichten schickst, deine Einstellungen zu Zyklus und Lebensphase, deine Sprach- und Stileinstellungen und ob Plus freigeschaltet ist. Beware of Me hat keinen Server und keine Statistik, deshalb werden diese Daten nicht an uns übermittelt und wir haben keinen Zugriff darauf.</p>
<p>2.3. Gesundheitsdaten: Einstellungen zu Zyklus und Lebensphase (etwa PMS, Periode, Perimenopause oder Menopause) können nach geltendem Recht Gesundheitsdaten sein. Diese Daten bleiben auf deinem Handy. Wir erhalten und verarbeiten sie nicht, und sie werden nie mit uns oder Dritten geteilt.</p>
<p>2.4. Kalender: Wenn du es erlaubst, liest die App den Kalender deines Handys, um die Termine des Tages auf dem Startbildschirm anzuzeigen. Der Kalender wird nur auf deinem Gerät gelesen und nie an uns oder andere gesendet. Du kannst diese Berechtigung jederzeit in den Einstellungen deines Handys ablehnen oder entziehen.</p>
<p>2.5. Käufe: Plus ist ein Einmalkauf über Google Play oder den App Store. Google bzw. Apple wickeln die Zahlung ab und verarbeiten deine Zahlungsdaten als eigenständige Verantwortliche nach ihren eigenen Datenschutzerklärungen. Die App erhält vom Store nur die Bestätigung, dass und wann Plus gekauft wurde, um Plus auf deinem Handy freizuschalten. Google und Apple stellen uns die Transaktionsdaten zur Verfügung, die wir für Buchhaltung, Steuern und Erstattungen brauchen, etwa Bestellnummer, Datum, Produkt, Preis und Land.</p>
<p>2.6. Zugriffsdaten der Website: Wenn du unsere Website besuchst, verarbeitet der Hosting-Anbieter automatisch technische Daten, die dein Browser übermittelt, darunter:</p>
{ul(["IP-Adresse", "Datum und Uhrzeit des Zugriffs", "Aufgerufene Seiten und Dateien", "Browsertyp, -version und Spracheinstellungen", "Gerätetyp und Betriebssystem"])}
<p>Diese Daten sind erforderlich, um die Website auszuliefern und ihre Stabilität und Sicherheit zu gewährleisten.</p>
<p>2.7. Kommunikation: Wenn du uns kontaktierst, verarbeiten wir die Angaben, die du uns dabei mitteilst.</p>"""),
        ("Zwecke und Rechtsgrundlagen der Verarbeitung", f"""<p>3.1. Wir verarbeiten personenbezogene Daten zu folgenden Zwecken:</p>
{ul(["Bereitstellung der Website", "Gewährleistung der Sicherheit und Stabilität der Dienste", "Abwicklung von Plus-Käufen, einschließlich Buchhaltung, Steuern und Erstattungen", "Beantwortung deiner Anfragen", "Erfüllung rechtlicher Pflichten"])}
<p>3.2. Wir verarbeiten personenbezogene Daten nur, soweit das Gesetz es erlaubt, insbesondere weil es erforderlich ist,</p>
{ul(["um die von dir genutzten Dienste einschließlich Plus bereitzustellen (Vertragserfüllung)", "für unser berechtigtes Interesse an sicheren und stabilen Diensten und an der Beantwortung von Anfragen", "um rechtliche Pflichten zu erfüllen, etwa handels- und steuerrechtliche Vorschriften"])}
<p>Soweit die DSGVO gilt, sind das Art. 6 Abs. 1 lit. b, f und c DSGVO. Soweit die LGPD gilt, Art. 7 V, IX und II LGPD.</p>"""),
        ("Hosting und Infrastruktur", """<p>Die App nutzt keine Server von uns: Sie funktioniert vollständig auf deinem Handy.</p>
<p>Die Website wird von einem externen Hosting-Anbieter betrieben, der die nötige Infrastruktur bereitstellt und die in Abschnitt 2.6 beschriebenen Zugriffsdaten in unserem Auftrag verarbeitet.</p>
<p>Alle Schriften, Bilder und Dateien der Website werden über unser eigenes Hosting ausgeliefert. Wir laden keine Schriften oder Skripte von Google oder anderen Content-Delivery-Netzwerken.</p>
<p>Rechtsgrundlage: unser berechtigtes Interesse an einer sicheren und zuverlässigen Website.</p>"""),
        ("Cookies und lokale Speicherung", """<p>5.1. Unsere Website verwendet keine Cookies und speichert nichts auf deinem Gerät.</p>
<p>5.2. Die App speichert deine Daten auf deinem Handy (Abschnitt 2.2). Das ist unbedingt erforderlich, um die von dir gewünschte App bereitzustellen, daher ist keine Einwilligung nötig.</p>
<p>5.3. Du kannst deine App-Daten jederzeit in den Einstellungen der App exportieren, importieren oder löschen. Beim Deinstallieren der App werden sie ebenfalls gelöscht.</p>"""),
        ("Statistik", """<p>Wir verwenden in der App und auf der Website keine Statistik-, Tracking- oder Werbetools. Wir erheben keine Nutzungsstatistiken und erstellen keine Nutzerprofile.</p>"""),
        ("Apps und Dienste Dritter", """<p>Wenn du eine Nachricht sendest, öffnet die App die Teilen-Optionen deines Handys mit dem fertigen Text, zum Beispiel WhatsApp, Telegram, Signal, SMS, E-Mail oder Story. Die App, die du wählst, verschickt die Nachricht nach ihren eigenen Bedingungen und Datenschutzbestimmungen. Wir sehen deine Nachrichten nie, und auch nicht, an wen du sie schickst.</p>
<p>Wenn du das Backup deines Handys nutzt (zum Beispiel Google- oder iCloud-Backup), kann dein Handy die App-Daten in dieses Backup aufnehmen. Dafür gelten die Bedingungen von Google oder Apple.</p>
<p>Für Dienste Dritter gelten deren eigene Bedingungen und Datenschutzerklärungen; das Unternehmen ist für deren Umgang mit Daten nicht verantwortlich.</p>"""),
        ("Weitergabe von Daten und internationale Übermittlungen", f"""<p>8.1. Wir geben personenbezogene Daten nur weiter, wenn es erforderlich ist:</p>
{ul(["an Dienstleister (Hosting der Website), die als Auftragsverarbeiter nach unseren Weisungen handeln", "an Google und Apple zur Abwicklung von Plus-Käufen", "an Behörden, wenn wir rechtlich oder durch gerichtliche Anordnung dazu verpflichtet sind"])}
<p>Wir verkaufen deine personenbezogenen Daten nicht und geben sie nicht an Werbetreibende oder Datenhändler weiter.</p>
<p>8.2. The Dino Labs LLC hat ihren Sitz in den USA. Werden personenbezogene Daten in Länder außerhalb der EU/des EWR oder Brasiliens übermittelt, geschieht das nur mit den Garantien, die das anwendbare Recht verlangt, etwa Angemessenheitsbeschlüssen oder Standardvertragsklauseln.</p>"""),
        ("Speicherdauer und Sicherheit", """<p>9.1. Speicherdauer: Zugriffsdaten der Website speichert der Hosting-Anbieter nur so lange, wie es für die Auslieferung der Website und die Aufklärung von Sicherheitsvorfällen nötig ist, danach werden sie gelöscht. Transaktionsdaten zu Käufen bewahren wir so lange auf, wie es handels- und steuerrechtlich vorgeschrieben ist. Nachrichten, die du uns schickst, löschen wir, sobald dein Anliegen erledigt ist, sofern keine gesetzlichen Aufbewahrungspflichten bestehen.</p>
<p>9.2. App-Daten bleiben auf deinem Handy, bis du sie in den Einstellungen löschst oder die App deinstallierst.</p>
<p>9.3. Sicherheit: Wir treffen geeignete technische und organisatorische Maßnahmen, um personenbezogene Daten vor unbefugtem Zugriff, Verlust, Zerstörung oder Veränderung zu schützen.</p>"""),
        ("Deine Rechte", f"""<p>10.1. Je nach dem für dich geltenden Recht (zum Beispiel der DSGVO in der EU oder der LGPD in Brasilien) hast du das Recht,</p>
{ul(["Auskunft über deine Daten und eine Kopie davon zu erhalten", "unrichtige oder unvollständige Daten berichtigen zu lassen", "deine Daten löschen zu lassen", "bestimmte Verarbeitungen einschränken zu lassen oder ihnen zu widersprechen", "deine Daten in einem übertragbaren Format zu erhalten", "eine Einwilligung jederzeit zu widerrufen, ohne dass die bisherige Verarbeitung berührt wird"])}
<p>10.2. So übst du deine Rechte aus: Schreib uns an <a href="mailto:{{email}}">{{email}}</a>. Wir antworten innerhalb der gesetzlichen Frist, in der Regel innerhalb von 30 Tagen. Da deine App-Daten nur auf deinem Handy gespeichert sind, können wir sie nicht für dich einsehen, berichtigen oder löschen; das kannst du selbst in den Einstellungen der App tun.</p>
<p>10.3. Beschwerderecht: Du hast das Recht, dich bei der Datenschutz-Aufsichtsbehörde in dem Land zu beschweren, in dem du wohnst.</p>"""),
        ("Datenschutz von Kindern", """<p>Die Dienste richten sich an Personen ab 16 Jahren. Wir erheben wissentlich keine personenbezogenen Daten von Kindern unter 16 Jahren. Wenn du glaubst, dass ein Kind uns personenbezogene Daten übermittelt hat, schreib uns an <a href="mailto:{email}">{email}</a>.</p>"""),
        ("Kein medizinischer Rat", """<p>Beware of Me ist keine medizinische App. Sie stellt keine Diagnosen, behandelt nichts und sagt keine Beschwerden voraus.</p>"""),
        ("Änderungen dieser Datenschutzerklärung", """<p>Wir können diese Datenschutzerklärung anpassen, um Änderungen der Dienste, unserer Abläufe oder der Rechtslage abzubilden. Wenn sich ändert, wie die App mit Daten umgeht, etwa falls freiwillige Konten hinzukommen, passen wir diese Erklärung an, bevor die Änderung erscheint. Die aktuelle Fassung ist immer unter bewareofme.app/de/privacy abrufbar.</p>"""),
    ],
)
