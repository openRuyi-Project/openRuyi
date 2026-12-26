# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-sandbox-windows-acl
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Windows ACL write-restriction sandbox backend (restricted-token spawn with capability-SID write allowlist) for the DeepSeek Harness sandbox seam
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:9bb1faa602bfc2076cc442ce261ebb0060de005519d3cc3e5993b326b72eb6c6
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-sandbox-windows-acl/-/dsh-sandbox-windows-acl-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-sandbox-windows-acl) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-lazy-require) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-win32-process) = 0.3.0-rc.5
BuildRequires:  npm(koffi) = 3.1.1
BuildRequires:  npm(yaml) = 2.9.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-lazy-require) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-win32-process) = 0.3.0-rc.5
Requires:       npm(koffi) = 3.1.1
Requires:       npm(yaml) = 2.9.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-subprocess) = 0.3.0-rc.5

%description
Windows ACL write-restriction sandbox backend (restricted-token spawn with capability-SID write allowlist) for the DeepSeek Harness sandbox seam

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sandbox-windows-acl/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sandbox-windows-acl/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-sandbox-windows-acl

%changelog
%autochangelog
