# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-tool-web
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Model-facing web tools (web_search, web_fetch) over the DeepSeek Harness web capability seam (ctx.web)
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:3e293006d41ac0011f91f8dfa664ad6fa419d635743a73372ffece10854a7aa0
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-tool-web/-/dsh-tool-web-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-tool-web) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-output-retention) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@joplin/turndown-plugin-gfm) = 1.0.73
BuildRequires:  npm(turndown) = 7.2.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-web) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-output-retention) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@joplin/turndown-plugin-gfm) = 1.0.73
Requires:       npm(turndown) = 7.2.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-agent) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-tools) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-web) = 0.3.0-rc.5

%description
Model-facing web tools (web_search, web_fetch) over the DeepSeek Harness web capability seam (ctx.web)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-tool-web/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-tool-web/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-tool-web

%changelog
%autochangelog
