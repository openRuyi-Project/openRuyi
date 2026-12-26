# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-session-format-v3-to-v4
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Streaming tool-role migration and delivery validation from Session V3 to V4
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:51d46e53094fa8436ecf28f6d34f8d6cf02566df229dd12ec380efcd0d7ffc72
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-session-format-v3-to-v4/-/dsh-session-format-v3-to-v4-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-session-format-v3-to-v4) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-session-format-v2-to-v3) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-session-format) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-session-format-v2-to-v3) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Streaming tool-role migration and delivery validation from Session V3 to V4

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v3-to-v4/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v3-to-v4/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-session-format-v3-to-v4

%changelog
%autochangelog
