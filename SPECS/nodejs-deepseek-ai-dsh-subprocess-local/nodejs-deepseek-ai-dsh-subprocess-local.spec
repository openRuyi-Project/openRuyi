# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-subprocess-local
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Local-subprocess implementation of the DeepSeek Harness subprocess seam
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:fc31af22fe8b027788afa6a6ae0d96f826b664f5426f7fa74b58141948b7f0b1
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-subprocess-local/-/dsh-subprocess-local-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-subprocess-local) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-lazy-require) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-win32-process) = 0.3.0-rc.5
BuildRequires:  npm(koffi) = 3.1.1
BuildRequires:  npm(node-pty) = 1.2.0-beta.15
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-lazy-require) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-win32-process) = 0.3.0-rc.5
Requires:       npm(koffi) = 3.1.1
Requires:       npm(node-pty) = 1.2.0-beta.15
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-timeout) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Local-subprocess implementation of the DeepSeek Harness subprocess seam

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-subprocess-local/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-subprocess-local/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-subprocess-local

%changelog
%autochangelog
