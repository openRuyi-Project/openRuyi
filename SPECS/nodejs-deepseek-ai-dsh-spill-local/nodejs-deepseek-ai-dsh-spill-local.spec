# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-spill-local
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Local-filesystem implementation of the DeepSeek Harness spill storage seam (private session-scoped files)
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:c829c6ca13445988971b3bebe9e4d36ba2cc0ace645a95d8173b670b249d97b4
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-spill-local/-/dsh-spill-local-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-spill-local) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/dsh-spill) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/dsh-spill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Local-filesystem implementation of the DeepSeek Harness spill storage seam (private session-scoped files)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-spill-local/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-spill-local/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-spill-local

%changelog
%autochangelog
