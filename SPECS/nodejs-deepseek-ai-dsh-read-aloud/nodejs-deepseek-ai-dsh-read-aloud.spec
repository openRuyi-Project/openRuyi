# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-read-aloud
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Experimental paced read-aloud of assistant replies for browser clients
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:9fd4a2669af8de5e8535bcde9c0bb826a8ff88b6b463a79e2437b9d7160a1af6
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-read-aloud/-/dsh-read-aloud-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-read-aloud) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-persistence) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-text-to-speech) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-persistence) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-text-to-speech) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5

%description
Experimental paced read-aloud of assistant replies for browser clients

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-read-aloud/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-read-aloud/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-read-aloud

%changelog
%autochangelog
