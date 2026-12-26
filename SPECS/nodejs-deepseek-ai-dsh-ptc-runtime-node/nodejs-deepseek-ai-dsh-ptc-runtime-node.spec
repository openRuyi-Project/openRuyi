# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-ptc-runtime-node
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Node PTC execution with async function, REPL, scoped REPL and VM Script evaluators and optional retained state
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:e4ce062f1821370a3027b27abf5457b753101fcd838736dbc326f6f0256a5104
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-ptc-runtime-node/-/dsh-ptc-runtime-node-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-ptc-runtime-node) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(acorn) = 8.19.2
BuildRequires:  npm(acorn-walk) = 8.3.5
BuildRequires:  npm(birpc) = 4.2.0
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-ptc-runtime) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(acorn) = 8.19.2
Requires:       npm(acorn-walk) = 8.3.5
Requires:       npm(birpc) = 4.2.0
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-ptc-runtime) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox-policy) = 0.3.0-rc.5

%description
Node PTC execution with async function, REPL, scoped REPL and VM Script evaluators and optional retained state

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-ptc-runtime-node/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-ptc-runtime-node/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-ptc-runtime-node

%changelog
%autochangelog
