# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-session-format-v1-to-v2
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Frozen released-v1 Session codec and assistant-stream migration to v2
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:5e9a492b4dc565d08864e44b4759c4a6dbcd331a14ca6103b99544e6d5fa29ee
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-session-format-v1-to-v2/-/dsh-session-format-v1-to-v2-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-session-format-v1-to-v2) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format-v0-to-v1) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format-v0-to-v1) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-values) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Frozen released-v1 Session codec and assistant-stream migration to v2

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v1-to-v2/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v1-to-v2/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v1-to-v2

%changelog
%autochangelog
