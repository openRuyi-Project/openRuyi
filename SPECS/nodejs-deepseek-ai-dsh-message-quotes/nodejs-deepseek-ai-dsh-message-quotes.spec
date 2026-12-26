# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-message-quotes
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Selected-text quotation and Markdown blockquote presentation
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:f1c6df09316b2e7f7cfeab721045a14bce43d1b9fdae7912b6168d65778532ba
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-message-quotes/-/dsh-message-quotes-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-message-quotes) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Selected-text quotation and Markdown blockquote presentation

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-message-quotes/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-message-quotes/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-message-quotes

%changelog
%autochangelog
