# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-api-terminal-controller
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Session-owned interactive terminals with shell discovery, screen recovery and typed Remote control
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:254e3a52b3a845c8a22226176fcf2d5c3f655109bfc407ed1b25c6eb1e21c0f5
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-api-terminal-controller/-/dsh-api-terminal-controller-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-api-terminal-controller) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-deque) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-lazy-require) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@xterm/addon-serialize) = 0.14.0
BuildRequires:  npm(@xterm/headless) = 6.0.0
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-deque) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-lazy-require) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@xterm/addon-serialize) = 0.14.0
Requires:       npm(@xterm/headless) = 6.0.0
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Session-owned interactive terminals with shell discovery, screen recovery and typed Remote control

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-api-terminal-controller/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-api-terminal-controller/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-api-terminal-controller

%changelog
%autochangelog
