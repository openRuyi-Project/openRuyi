# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-exec-host
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Runs tool-owned functions in provider-managed execution processes, with calls back to host handlers
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:49b545edda9b73d81d808345bb9ad6e8641698646d4c1b4ce30df346938a61a6
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-exec-host/-/dsh-exec-host-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-exec-host) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-bwrap) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-file-operations) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-sandbox) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-bwrap) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-file-operations) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-llm) = 0.3.0-rc.5

%description
Runs tool-owned functions in provider-managed execution processes, with calls back to host handlers

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-exec-host/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-exec-host/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-exec-host

%changelog
%autochangelog
